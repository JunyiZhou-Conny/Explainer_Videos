# Offline check (2026-11-30) for E9 S07: who says no, and in which order? retrieve at b75a300 in mock mode,
# FastAPI TestClient, no AWS, no network. The key is a fake practice value, never a real one.
# Run: PY=<a venv with src/retrieve installed> ; $PY -B -I key_gate.py   (from any folder outside the repo)
import os
os.environ["CAREONEX_MOCK"] = "1"
os.environ.pop("CAREONEX_API_KEY", None)
from fastapi.testclient import TestClient
from careonex_retrieve.app import app

Q = {"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}
def show(label, r):
    body = r.text if len(r.text) < 140 else r.text[:140] + "..."
    print(f"{label:<44} {r.status_code}  {r.headers.get('content-type')}  {body}")

with TestClient(app) as c:
    show("key unset: POST /retrieve, no header", c.post("/retrieve", json=Q))
    os.environ["CAREONEX_API_KEY"] = "practice-key-not-real-0123456789abcdef"
    show("GET /health, no header", c.get("/health"))
    show("GET /, no header", c.get("/"))
    show("GET /openapi.json, no header", c.get("/openapi.json"))
    show("GET /docs, no header", c.get("/docs"))
    show("POST /retrieve, no header", c.post("/retrieve", json=Q))
    show("POST /retrieve, wrong key", c.post("/retrieve", json=Q, headers={"x-api-key": "nope"}))
    show("POST /retrieve, right key, header X-API-KEY", c.post("/retrieve", json=Q, headers={"X-API-KEY": os.environ["CAREONEX_API_KEY"]}))
    show("POST /retrieve, no header, bad body", c.post("/retrieve", json={"query": "x"}))
    show("POST /retrieve, right key, bad body", c.post("/retrieve", json={"query": "x"}, headers={"x-api-key": os.environ["CAREONEX_API_KEY"]}))
    show("POST /rerank, no header", c.post("/rerank", json={"query": "q", "passages": [{"id": "a", "text": "t"}]}))
    show("GET /corpus, no header", c.get("/corpus"))
