"""E6 offline check: the mock answer to the season's question, re-computed with the formula of
src/retrieve/careonex_retrieve/mock.py:19-45 (no AWS, no dependencies). Usage, from a milestone4 checkout:
    python3 -I -B <this file> src/retrieve/careonex_retrieve/mock_corpus.json
Expected (2026-11-30): 14 passages; top five 0.733, 0.6, 0.533, 0.533, 0.467, all the curated NJ limits summary."""
import json
import re
import sys

corpus = json.load(open(sys.argv[1], encoding="utf-8"))["passages"]
WORD = re.compile(r"[a-z0-9]+")
STOP = frozenset("a an and are can do does for from how i in is it me my of on or the to what who with".split())


def words(text):
    return {w for w in WORD.findall(text.lower()) if len(w) > 1 and w not in STOP}


query, program = "What is the income limit for MLTSS in New Jersey?", "MLTSS"
wanted = words(f"{query} {program}")
scored = []
for item in corpus:
    heading = wanted & words(f"{item['heading_path']} {item['program']}")
    text = wanted & words(item["text"])
    if heading or text:
        scored.append((round((2 * len(heading) + len(text)) / (3 * len(wanted)), 3), item))
scored.sort(key=lambda pair: -pair[0])
print("passages:", len(corpus), "| search words:", sorted(wanted))
for score, item in scored[:5]:
    print(score, item["id"], "preferred" if item.get("preferred") else "")
