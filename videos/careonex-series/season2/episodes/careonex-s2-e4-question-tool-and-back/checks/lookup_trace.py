"""E4 check: one lookup_program_info, end to end, with only Bedrock faked. No AWS call is possible.

Runs the REAL retrieve app (uvicorn, a free localhost port) and the REAL voice tool code; prints
  1. the HTTP request the voice tool sends, literally (method, path, headers, body);
  2. every Bedrock Retrieve call retrieve makes (query, numberOfResults, filter, thread, start time);
  3. what each of retrieve's stops did (dropped table row, superseded, curated pin, cut);
  4. retrieve's JSON answer (knowledge_base_id is the fake id) and its INFO log line;
  5. the tool result the voice model gets (order, fields, guidance size) and the three Nova events;
  6. failure mappings (422, 401, 502 throttle, timeout, connection refused, nothing found);
  7. the typed path POST /api/ask through the real web bridge.

The fake Bedrock returns passages we CHOSE (texts from the team's mock corpus and API.md, plus two marked [toy]
passages); everything after "Bedrock answered" is the project's own code.

Run (from a scratch copy of the repo, never inside the team repo):
  cd tests/integration && uv sync --frozen && uv run --frozen python <this file>
"""
import asyncio
import importlib.util
import io
import json
import logging
import os
import socket
import sys
import threading
import time
from pathlib import Path

os.environ.update(AWS_ACCESS_KEY_ID="testing", AWS_SECRET_ACCESS_KEY="testing", AWS_DEFAULT_REGION="us-east-1",
                  CAREONEX_KB_ID="KB-FAKE-0000")
for name in ("AWS_PROFILE", "CAREONEX_API_KEY", "CAREONEX_RETRIEVE_API_KEY", "CAREONEX_RETRIEVE_RERANK",
             "CAREONEX_MOCK", "CAREONEX_VOICE_SEARCH_MODE"):
    os.environ.pop(name, None)

import uvicorn  # noqa: E402
from botocore.exceptions import ClientError  # noqa: E402
from careonex_retrieve import app as rapp  # noqa: E402
from careonex_retrieve import retriever  # noqa: E402
from careonex_voice import config as vconfig  # noqa: E402
from careonex_voice.knowledge import retrieval  # noqa: E402
from careonex_voice.providers.nova_sonic import events  # noqa: E402
from careonex_voice.tools import handle_tool  # noqa: E402

REPO = Path.cwd().resolve().parents[1]
CORPUS = {p["id"]: p for p in json.loads((REPO / "src/retrieve/careonex_retrieve/mock_corpus.json").read_text())["passages"]}


def item(text, *, title, program, date, key, source_id="nj_doas", heading="", url="https://www.nj.gov/x", score=0.8, **md):
    meta = {"title": title, "program": program, "source_id": source_id, "heading_path": heading, "source_url": url}
    if date:
        meta["effective_date"] = date
    meta.update(md)
    return {"content": {"text": text}, "score": score, "location": {"s3Location": {"uri": f"s3://bucket/{key}"}},
            "metadata": meta}


def from_corpus(cid, score):
    p = CORPUS[cid]
    sid = p.get("source_id") or cid.split("/")[0]
    return item(p["text"], title=p["title"], program=p["program"], date=p["effective_date"] or None,
                key=f"chunks/{cid.replace('#', '/')}.md", source_id=sid, heading=p["heading_path"],
                url=p["source_url"], score=score)


GUIDANCE_TEXT = ("**1 Required Documents** > **2 Income Eligibility**\n\nIf your income is higher than $2,982 per month "
                 "in 2026, then you will need to establish a Qualified Income Trust (QIT) to be considered "
                 "income-eligible for MLTSS.")  # src/retrieve/API.md example (deployed answer, 2026-11-11), untrimmed sentence
MAIN = [
    item(GUIDANCE_TEXT, title="MLTSS Application Guidance", program="NJ FamilyCare / Medicaid MLTSS", date="2026-04-10",
         key="chunks/nj_dmahs/nj_dmahs_mltss_application_guidance_2026.pdf/0015.md", source_id="nj_dmahs",
         heading="1 Required Documents > 2 Income Eligibility", score=0.80),
    item("[toy] |Program|Income limit|\n|---|---|\n|MLTSS|$2,982/mo|", title="DoAS Programs Side-by-Side (2026)",
         program="All DoAS programs", date="2026-01-01", key="chunks/nj_doas/nj_doas_programs_side_by_side_2026.pdf/0007.md",
         score=0.79),  # no table_verified -> the table rule drops it
    item("[toy] The MLTSS income limit was $2,901 per month in 2025.", title="[toy] An older MLTSS page",
         program="NJ FamilyCare / Medicaid MLTSS", date="2025-06-01", key="chunks/nj_dmahs/toy_2025.md",
         source_id="nj_dmahs", score=0.78),  # a 2025 figure for the same program -> superseded
    from_corpus("careonex_curated/nj_doas_2026_program_limits#1", 0.77),  # also found by the curated search
    from_corpus("nj_doas/nj_doas_county_offices_adrc#0", 0.76),
    from_corpus("nj_doas/nj_doas_jacc_brochure_en#1", 0.75),
    from_corpus("nj_doas/nj_doas_pace#0", 0.74),
    from_corpus("nj_doas/nj_doas_statewide_respite#0", 0.73),
    from_corpus("medicare_cms/medicare_home_health_services_coverage#2", 0.72),
    from_corpus("va/va_aid_attendance_housebound#0", 0.71),
]
CURATED = [from_corpus(f"careonex_curated/nj_doas_2026_program_limits#{i}", 0.9 - i / 100) for i in (1, 4, 2, 0, 5, 3, 6)]


class CountingBedrock:
    """Same method and arguments as bedrock-agent-runtime; records every call; 0.30 s per call."""

    def __init__(self):
        self.calls, self.error, self.delay, self.empty = [], None, 0.30, False
        self.t0 = time.perf_counter()

    def retrieve(self, knowledgeBaseId, retrievalQuery, retrievalConfiguration):
        cfg = retrievalConfiguration["vectorSearchConfiguration"]
        self.calls.append({"t_start_ms": int((time.perf_counter() - self.t0) * 1000), "thread": threading.current_thread().name,
                           "kb": knowledgeBaseId, "query": retrievalQuery["text"], "numberOfResults": cfg["numberOfResults"],
                           "filter": cfg.get("filter")})
        time.sleep(self.delay)
        if self.error:
            raise ClientError({"Error": {"Code": self.error, "Message": "arn:aws:bedrock:us-east-1:<ACCOUNT>:knowledge-base/X"}},
                              "Retrieve")
        if self.empty:
            return {"retrievalResults": []}
        curated = (cfg.get("filter") or {}).get("equals", {}).get("value") == "careonex_curated"
        return {"retrievalResults": CURATED if curated else MAIN[: cfg["numberOfResults"]]}


SEEN = []


def serve():
    @rapp.app.middleware("http")
    async def record(request, call_next):
        body = await request.body()
        SEEN.append({"line": f"{request.method} {request.url.path} HTTP/{request.scope.get('http_version')}",
                     "headers": dict(request.headers), "body": body.decode()})
        return await call_next(request)

    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(rapp.app, host="127.0.0.1", port=port, log_level="warning"))
    threading.Thread(target=server.run, daemon=True).start()
    while not server.started:
        time.sleep(0.05)
    return f"http://127.0.0.1:{port}"


def lookup(args):
    return json.loads(asyncio.run(handle_tool("lookup_program_info", json.dumps(args))))


def h(title):
    print(f"\n===== {title}")


def short(p, n=70):
    return {k: (v[:n] + "…" if isinstance(v, str) and len(v) > n else v) for k, v in p.items()}


def main():
    url = serve()
    retrieval.RETRIEVE_URL = url
    vconfig.RETRIEVE_URL = url
    fake = CountingBedrock()
    rapp._runtime = fake
    log_buf = io.StringIO()
    handler = logging.StreamHandler(log_buf)
    logging.getLogger("careonex_retrieve.retriever").addHandler(handler)
    logging.getLogger("careonex_retrieve.retriever").setLevel(logging.INFO)

    args = {"query": "What is the income limit for MLTSS in New Jersey?", "program": "MLTSS", "age": "74", "county": "Monmouth"}
    h("0. Nova's toolUse arguments (chosen by us; Nova decides them in a real call)")
    print(json.dumps(args))
    text, facts, ignored = retrieval.build_lookup_query(args["query"], args["age"], None, args["county"])
    print("build_lookup_query ->", repr(text), facts, ignored)
    print("build_lookup_query(county='New Jersey') ->", retrieval.build_lookup_query(args["query"], None, None, "New Jersey"))
    print("curated_section_groups('MLTSS', query) ->", retriever.curated_section_groups("MLTSS", text))
    print("curated_section_groups('MLTSS', bare question) ->", retriever.curated_section_groups("MLTSS", args["query"]))
    print("build_filter('MLTSS') ->", json.dumps(retriever.build_filter("MLTSS")))

    t = time.perf_counter()
    result = lookup(args)
    wall = int((time.perf_counter() - t) * 1000)

    h("1. The HTTP request the voice tool sent")
    req = SEEN[-1]
    print(req["line"])
    for k in ("host", "content-type", "content-length", "user-agent", "x-api-key"):
        if k in req["headers"]:
            print(f"{k}: {req['headers'][k]}")
    print()
    print(req["body"])

    h("2. Bedrock Retrieve calls made by retrieve for that one request")
    for c in fake.calls:
        print(json.dumps(c))
    print("count:", len(fake.calls))

    h("3. retrieve's stops, re-run on the same fake results (retriever.candidate_pool)")
    fake2 = CountingBedrock()
    cp = retriever.candidate_pool(fake2, "KB-FAKE-0000", text, 5, retriever.build_filter("MLTSS"), program_hint="MLTSS")
    print("asked Bedrock for numberOfResults =", fake2.calls[0]["numberOfResults"], "| main search returned", len(MAIN))
    print("dropped_unverified:", cp.dropped_unverified)
    print("superseded:", json.dumps(cp.superseded))
    print("pool after table rule + prefer_latest:", [p.title for p in cp.pool])
    print("rerank_mode:", cp.rerank_mode, "| rerank_status:", cp.rerank_status)
    print("curated groups:", cp.curated_groups, "| curated pin:", [p.heading_path.split(" > ")[-1][:40] for p in cp.curated])
    print("final (pin, then cut to 5):", [(p.title[:40], p.effective_date, p.preferred) for p in cp.final])
    print("latency_ms (search, both calls in parallel, 0.30 s each):", cp.latency_ms)

    h("4. retrieve's INFO log line for the request (what `docker compose logs retrieve` would show)")
    print(log_buf.getvalue().strip().splitlines()[0])

    h("5. The tool result the voice model gets (wall time %d ms)" % wall)
    print("keys:", list(result))
    for i, p in enumerate(result["passages"]):
        print(i, json.dumps(short({k: p.get(k) for k in ("document", "program", "effective_date", "year", "preferred", "chunk_id", "text")}, 60)))
    print("guidance chars:", len(result["guidance"]))
    print("guidance tail:", result["guidance"][-160:])
    raw_order = [p["title"][:40] for p in retrieval._post_json(f"{url}/retrieve", json.loads(req["body"]), 12)["passages"]]
    print("retrieve's order :", raw_order)
    print("voice model order:", [p["document"][:40] for p in result["passages"]])

    h("6. The three events back to Nova (UUIDs replaced by placeholders)")
    evs = events.tool_result_events("<prompt-uuid>", "<content-uuid>", "<tool-use-id>", json.dumps(result))
    for e in evs:
        print(len(e), "bytes:", e[:230] + ("…" if len(e) > 230 else ""))

    h("7. Failure mappings")
    import urllib.request
    import urllib.error
    def post(body, headers=None):
        r = urllib.request.Request(f"{url}/retrieve", data=json.dumps(body).encode(), method="POST",
                                   headers={"content-type": "application/json", **(headers or {})})
        try:
            with urllib.request.urlopen(r, timeout=5) as resp:
                return resp.status, resp.read().decode()[:200]
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode()[:300]
    n0 = len(fake.calls)
    print("422:", post({"query": "x"}))
    os.environ["CAREONEX_API_KEY"] = "demo-key"
    print("401 (no key):", post({"query": "What is the income limit for MLTSS?"}), "| Bedrock calls made:", len(fake.calls) - n0)
    print("voice tool, no key ->", lookup(args)["error"])
    os.environ.pop("CAREONEX_API_KEY")
    fake.error = "ThrottlingException"
    print("502:", post({"query": "What is the income limit for MLTSS?"}))
    r = lookup(args)
    print("voice tool, throttled ->", r["error"], "| passages:", r["passages"])
    print("  guidance:", r["guidance"])
    fake.error = None
    fake.delay = 1.0
    retrieval.RETRIEVE_TIMEOUT_S = 0.3
    import careonex_voice.knowledge.retrieval as rmod
    rmod.RETRIEVE_TIMEOUT_S = 0.3
    print("voice tool, slow retrieve (timeout 0.3 s) ->", lookup(args)["error"])
    rmod.RETRIEVE_TIMEOUT_S = 12.0
    fake.delay = 0.0
    retrieval.RETRIEVE_URL = "http://127.0.0.1:9"
    print("voice tool, retrieve not running ->", lookup(args)["error"])
    retrieval.RETRIEVE_URL = url
    fake.empty = True
    print("voice tool, nothing found ->", lookup(args)["error"])
    fake.empty = False
    retrieval.RETRIEVE_URL = ""
    print("voice tool, no URL configured ->", lookup(args)["error"])
    retrieval.RETRIEVE_URL = url

    h("8. The typed path: POST /api/ask through the real web bridge")
    from fastapi.testclient import TestClient
    os.environ["CAREONEX_VOICE_PROVIDER"] = "fake"
    spec = importlib.util.spec_from_file_location("e4_web_server", REPO / "src/web/server.py")
    server = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = server
    spec.loader.exec_module(server)
    n0 = len(fake.calls)
    with TestClient(server.app) as client:
        resp = client.post("/api/ask", json={"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5},
                           headers={"origin": "http://localhost:8765"})
        print(resp.status_code, "keys:", list(resp.json()), "| rerank_status:", resp.json()["rerank_status"])
        print("passage keys:", list(resp.json()["passages"][0]))
        print("titles:", [p["title"][:40] for p in resp.json()["passages"]])
        print("body sent to retrieve:", SEEN[-1]["body"])
        print("Bedrock calls for this typed question:", len(fake.calls) - n0)
        bad = client.post("/api/ask", json={"query": "What is the income limit?"}, headers={"origin": "https://evil.example"})
        print("foreign origin:", bad.status_code, bad.json())


if __name__ == "__main__":
    main()
