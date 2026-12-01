"""E4 check: retrieve's policies and the voice side's shaping on toy inputs, plus mock mode's answer. No network.

Run (scratch copy, the tests/integration venv has both packages):  uv run --frozen python <this file>
"""
import json
import os

os.environ["CAREONEX_MOCK"] = "1"

from careonex_retrieve import mock  # noqa: E402
from careonex_retrieve.retriever import Passage, prefer_latest  # noqa: E402
from careonex_voice.knowledge.passages import speakable_passage  # noqa: E402
from careonex_voice.knowledge.retrieval import delivery_order  # noqa: E402


def P(text, program, date=None):
    return Passage(text=text, score=None, source_url=None, title=text[:24], program=program, effective_date=date,
                   heading_path=None, s3_key=None)


print("== prefer_latest on three toy JACC passages")
kept, dropped = prefer_latest([
    P("[toy] JACC income limit: $2,901 per month in 2025.", "JACC", "2025-03-01"),
    P("[toy] JACC income limit: $4,855 per month in 2026.", "JACC", "2026-03-12"),
    P("[toy] Apply at your county office on aging.", "JACC", "2024-01-01"),
])
print("kept:", [p.text for p in kept])
print("superseded:", json.dumps(dropped))

print("\n== speakable_passage: before / after (inputs are the unit test's own, src/voice/tests/test_passage_format.py)")
raw = ("## **How to Apply**\n\n- Who: age **21 or older**, needs nursing-home level of care.\n"
       "- Income limit 2026: $2,982 per month for a single applicant.<br>Income above that requires a QIT.\n"
       "1. Call [member services](https://example.org/ms) on the plan card.\n")
table = "|Program|Age|Income limit 2026|\n|---|---|---|\n|JACC|60+|$4,855/mo|\n|MLTSS|21+|$2,982/mo|"
for t in (raw, table):
    print("BEFORE:\n" + t)
    print("AFTER:\n" + speakable_passage(t) + "\n")

print("== delivery_order: Bedrock's order a, b, c (c newest); the curated one is d")
ps = [{"id": "a", "effective_date": "2024-01-01"}, {"id": "b", "effective_date": "2025-01-01"},
      {"id": "c", "effective_date": "2026-03-01"}, {"id": "d", "effective_date": "2026-01-01", "preferred": True}]
print("baseline, not reranked:", [p["id"] for p in delivery_order(ps, "baseline", False)])
print("baseline, reranked:    ", [p["id"] for p in delivery_order(ps, "baseline", True)])
print("feedback:              ", [p["id"] for p in delivery_order(ps, "feedback", False)])

print("\n== mock mode: mock.search(question, 5, 'MLTSS')")
r = mock.search("What is the income limit for MLTSS in New Jersey?", 5, "MLTSS").as_dict()
print({k: v for k, v in r.items() if k != "passages"})
for p in r["passages"]:
    print(" ", p["score"], p["preferred"], p["program"], "|", p["heading_path"][-60:])
