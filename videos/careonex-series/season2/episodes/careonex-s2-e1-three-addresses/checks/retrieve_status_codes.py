# Offline check (2026-11-30): status codes of retrieve in mock mode via FastAPI TestClient.
# Run from a copy of src/retrieve: uv run --frozen python retrieve_status_codes.py   (no AWS; the key is a fake practice value)
import json, os
from fastapi.testclient import TestClient
os.environ["CAREONEX_MOCK"]="1"
from careonex_retrieve.app import app
def show(label, r):
    print("##", label, r.status_code, r.headers.get("content-type"))
    print(r.text[:900])
with TestClient(app) as c:
    show("health", c.get("/health"))
    show("root", c.get("/"))
    show("short query", c.post("/retrieve", json={"query":"x"}))
    show("mltss mock", c.post("/retrieve", json={"query":"What is the income limit for MLTSS in New Jersey?","top_k":5}))
    show("wrong method", c.get("/retrieve"))
    show("unknown path", c.get("/nope"))
    os.environ["CAREONEX_API_KEY"]="demo-key-not-real"
    show("no key", c.post("/retrieve", json={"query":"What is the income limit for MLTSS in New Jersey?","top_k":5}))
    show("health no key", c.get("/health"))
    show("good key", c.post("/retrieve", headers={"x-api-key":"demo-key-not-real"}, json={"query":"What is the income limit for MLTSS in New Jersey?","top_k":1}))
