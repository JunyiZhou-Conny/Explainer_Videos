#!/usr/bin/env python3
"""Build this episode's facts pack (data/*.json, data/*.csv, assets/*) from the project's own result files.

    python3 videos/rlvr-nuclei-story/data/build_facts.py --rlvr-root <RLVR project folder> \
        [--forbidden-file <local list of names/ids to block, kept outside the repo>]

It runs only on the machine that holds the RLVR project folder, never during a render: the render reads the
files this script wrote. Needs numpy, Pillow and contourpy.

What it does and does not do:
  - Every number is copied from a stored result file (listed in SOURCES.md and data/provenance.json). Values that
    appear in a report's text table are parsed from that table and cross-checked against the same report's JSON.
  - The only computations re-apply the project's own definitions to stored model answers (box IoU matching and
    vote clustering, imported from the frozen analysis script voting_threshold.py), and trace outlines of stored
    ground-truth masks. No model is run.
  - Validation split only (64 crops, 4 held-out patients). The official MoNuSeg test archive is never opened.
  - Nothing personal is written: the end-of-run scan blocks absolute paths, cluster paths and e-mail addresses, plus
    any names or ids listed in the local --forbidden-file (that list never enters the repository).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import contourpy
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
EPISODE = HERE.parent
ASSETS = EPISODE / "assets"

# Source files, relative to the RLVR project folder (SOURCES.md cites them with the prefix "RLVR/").
SRC = {
    "gateA2_txt": "local-notes/outside-the-box-1126/gatea/core/run_9b-gateA2.txt",
    "gateA2_json": "local-notes/outside-the-box-1126/gatea/core/run_9b-gateA2.json",
    "gateA1_9b_txt": "local-notes/outside-the-box-1126/gatea/core/run_9b-gateA1.txt",
    "gateA1_9b_json": "local-notes/outside-the-box-1126/gatea/core/run_9b-gateA1.json",
    "validate4_txt": "local-notes/outside-the-box-1126/gatea/core/run_9b-validate4.txt",
    "v170_txt": "local-notes/outside-the-box-1126/gatea/core/run_v170-gateA1.txt",
    "v170_json": "local-notes/outside-the-box-1126/gatea/core/run_v170-gateA1.json",
    "rollouts_txt": "local-notes/outside-the-box-1126/gatea/rollouts/rollouts-gateA1.txt",
    "voting_py": "local-notes/outside-the-box-1126/analysis-threshold/voting_threshold.py",
    "research_plan": "local-notes/paper-1119/RESEARCH-PLAN.md",
    "report_1113": "local-notes/mentor-report-1113/REPORT.md",
    "mechanism_1113": "local-notes/mentor-report-1113/mechanism/MECHANISM.md",
    "pilot": "S-Seg-RLVR-/runs/grpo_7b_example_50/result.json",
    "overnight": "S-Seg-RLVR-/runs/h200_overnight_20261016/experiment_summary.json",
    "sft_table": "S-Seg-RLVR-/runs/sft_20261017/review/sft-eight-arm-comparison.json",
    "oracle": "S-Seg-RLVR-/runs/grpo_20261020/diag-oracle/oracle.json",
    "g6x_summary": "S-Seg-RLVR-/runs/grpo_20261020/g6x-9b448c128-pq/summary.json",
    "demo_check": "S-Seg-RLVR-/runs/demo-20261127/check-sft-whole.json",
    "demo_result": "S-Seg-RLVR-/runs/demo-20261127/sft-whole/result.json",
    "demo_overlay": "S-Seg-RLVR-/runs/demo-20261127/sft-whole/overlay.png",
    "demo_instances": "S-Seg-RLVR-/runs/demo-20261127/sft-whole/instances.npy",
    "protocol": "S-Seg-RLVR-/data/monuseg_official30_grpo_v1/frozen_protocol.json",
    "validation": "S-Seg-RLVR-/data/monuseg_official30_grpo_v1/validation.jsonl",
}
DATASET = "S-Seg-RLVR-/data/monuseg_official30_grpo_v1"
Q2A = "local-notes/paper-1119/analysis/q2a-results"
RUNS = "S-Seg-RLVR-/runs/grpo_20261020"

# The three real validation crops (validation split only).
CROPS = {
    "A": {"id": "TCGA-21-5786-01Z-00-DX1_x128_y512", "role": "coverage + hook: same crop before and after RL"},
    "B": {"id": "TCGA-B0-5710-01Z-00-DX1_x768_y128", "role": "scoring: a real answer with hits, a near-miss and a box on no nucleus"},
    "C": {"id": "TCGA-G9-6363-01Z-00-DX1_x640_y512", "role": "task intro: large, clear nuclei"},
}

# Night-1 points on the 9B start's vote curve: key, label, greedy id, k=16 arm, kind, reward, lambda, seed, steps.
POINTS_9B = [
    ("start", "Start SFT model (9B 448 px)", "s9-h1c128:final", "s9-h1c128", "start", "-", None, None, 0),
    ("sft_s42", "Extra SFT seed 42", "q4-sftctl-lr2e5-s42:step300", "q4-sftctl-lr2e5-s42-c300", "sft", "sft", None, 42, 300),
    ("sft_s43", "Extra SFT seed 43", "q4-sftctl-lr2e5-s43:step300", "q4-sftctl-lr2e5-s43-c300", "sft", "sft", None, 43, 300),
    ("rl_l008_s42", "RL price 0.08 seed 42", "q4-obj008-s42:final-recovered", "q4-obj008-s42-c300", "rl", "obj", 0.08, 42, 300),
    ("rl_l008_s43", "RL price 0.08 seed 43", "q4-obj008-s43:final-resumed", "q4-obj008-s43-r250-c300", "rl", "obj", 0.08, 43, 300),
    ("rl_l025_s42", "RL price 0.25 seed 42", "q3a-obj025:final", "q3a-obj025", "rl", "obj", 0.25, 42, 300),
    ("rl_l025_s43", "RL price 0.25 seed 43", "q4-obj025-s43:step300", "q4-obj025-s43-c300-try2", "rl", "obj", 0.25, 43, 300),
    ("rl_l050_s42", "RL price 0.5 seed 42", "q3a-obj050:final", "q3a-obj050", "rl", "obj", 0.5, 42, 300),
    ("rl_l100_s42", "RL price 1.0 seed 42", "q4-obj100-s42:step300", "q4-obj100-s42-c300", "rl", "obj", 1.0, 42, 300),
    ("rl_pq_g6x", "RL PQ reward (G6x) seed 42", "g6x:final", "g6x", "rl", "pq", None, 42, 433),
]
# Other 9B points from the same start (members of the pooled -7.8; C2x = long continued SFT). Secondary.
POINTS_9B_EXTRA = [
    ("rl_pqcount_g8x", "RL PQ+count reward (G8x) seed 42", "g8x:final", "g8x", "rl", "pq+count", None, 42, 357),
    ("rl_pqcount_g8r", "RL PQ+count reward (G8r) seed 43", "g8r:final", None, "rl", "pq+count", None, 43, 190),
    ("rl_pqcount_g12", "RL PQ+count reward T=1.3 (G12) seed 42", "g12:final", None, "rl", "pq+count", None, 42, 711),
    ("sft_long_c2x", "Continued SFT 800 steps (C2x) seed 42", "c2x:final", "c2x", "sft", "sft", None, 42, 800),
]
POINTS_224 = [
    ("start", "Start SFT model (9B 224 px)", "224start:final", "start", "-"),
    ("g1", "RL foreground-overlap reward (G1)", "g1-224:final", "rl", "fg_iou"),
    ("g2", "RL PQ reward (G2)", "g2-224:final", "rl", "pq"),
    ("g3", "RL foreground + count + separation reward (G3)", "g3-224:final", "rl", "fg_iou+count+separation"),
    ("g5", "RL PQ reward higher learning rate (G5)", "g5-224:final", "rl", "pq"),
    ("c1", "Continued SFT (C1)", "c1-224:final", "sft", "sft"),
]
POINTS_27B = [
    ("start", "27B start S2 (checkpoint 256)", "<block start_greedy>", "start", "-"),
    ("g2", "RL PQ reward (G2)", "G2:final", "rl", "pq"),
    ("g5", "RL recall-weighted PQ (G5)", "G5:final", "rl", "wpq (FN 0.7, FP 0.3)"),
    ("sftctl", "Matched continued SFT", "sftctl:final", "sft", "sft"),
    ("g6", "RL PQ reward group of 16 (G6)", "G6:final", "rl", "pq"),
]
PAIRS_9B = [  # coverage gaps (union@16, paired crop bootstrap)
    ("resample_noise", "s9-h1c128-seed43 - s9-h1c128", "Same start, new sampling seed (pure noise)"),
    ("sft_minus_rl_s42", "q4-sftctl-lr2e5-s42-c300 - q3a-obj025", "Extra SFT minus RL price 0.25, seed 42"),
    ("sft_minus_rl_s43", "q4-sftctl-lr2e5-s43-c300 - q4-obj025-s43-c300-try2", "Extra SFT minus RL price 0.25, seed 43"),
    ("rl_minus_start_s42", "q3a-obj025 - s9-h1c128", "RL price 0.25 seed 42 minus start"),
    ("rl_minus_start_s43", "q4-obj025-s43-c300-try2 - s9-h1c128", "RL price 0.25 seed 43 minus start"),
    ("l008_minus_l025_s42", "q4-obj008-s42-c300 - q3a-obj025", "Price 0.08 minus price 0.25, seed 42"),
    ("l008_minus_l025_s43", "q4-obj008-s43-r250-c300 - q4-obj025-s43-c300-try2", "Price 0.08 minus price 0.25, seed 43"),
    ("l100_minus_l025_s42", "q4-obj100-s42-c300 - q3a-obj025", "Price 1.0 minus price 0.25, seed 42"),
    ("l025_seed_gap", "q4-obj025-s43-c300-try2 - q3a-obj025", "Price 0.25: seed 43 minus seed 42"),
]
# Generic leaks only. Names, institutions and account ids to block are read from a file kept OUTSIDE the repository
# (--forbidden-file, one regular expression per line), so this public script never spells them out.
FORBIDDEN = [r"/Users/", r"/home/", r"/n/[a-z]+/", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}"]


class Prov:
    """Records every source file read: relative path, bytes, sha256."""

    def __init__(self, root: Path):
        self.root, self.files = root, {}

    def path(self, rel: str) -> Path:
        p = self.root / rel
        if p.is_file() and rel not in self.files:
            self.files[rel] = {"bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
        return p


def r4(x):
    return None if x is None else round(float(x), 4)


def lines_of(prov, key):
    return prov.path(SRC[key]).read_text().splitlines()


def find_line(lines, pattern, start=0, stop=None):
    rx = re.compile(pattern)
    for i in range(start, len(lines) if stop is None else stop):
        if rx.search(lines[i]):
            return i
    raise KeyError(pattern)


def block_range(lines, title_prefix):
    s = find_line(lines, "^BLOCK " + re.escape(title_prefix))
    try:
        e = find_line(lines, "^BLOCK ", s + 1)
    except KeyError:
        e = len(lines)
    return s, e


GREEDY_RX = re.compile(
    r"^  (?P<id>\S+)\s+box (?P<btp>\d+)/(?P<bfp>\d+)\s+SAM (?P<stp>\d+)/(?P<sfp>\d+)\s+PQ (?P<pq>\d\.\d+) "
    r"dTP (?P<dtp>[+-]\d+\.\d) \[(?P<lo>[+-]\d+\.\d), (?P<hi>[+-]\d+\.\d)\](?: \(crop \[[^\]]*\]\))? "
    r"m_eff (?P<meff>\d+) \[(?P<mlo>\d+),(?P<mhi>\d+)\] agr (?P<agr>\d\.\d+)")


def parse_greedy_lines(lines, s, e, txtkey):
    out = {}
    g0 = find_line(lines, r"^GREEDY POINTS", s, e)
    for i in range(g0 + 1, e):
        m = GREEDY_RX.match(lines[i])
        if m:
            d = m.groupdict()
            d["line"] = i + 1
            d["file"] = txtkey
            out[d["id"]] = d
        elif lines[i].startswith("  dTP same-sign"):
            break
    return out


def parse_support(lines, s, e):
    out = {}
    h = find_line(lines, r"SUPPORT \(box proxy, k = 16\)", s, e)
    for i in range(h + 2, e):
        parts = lines[i].split()
        if len(parts) != 12:
            break
        out[parts[0]] = {"psr": parts[1], "union": parts[2], "never": parts[7], "box_s": parts[8], "tp_s": parts[9],
                         "fp_s": parts[10], "invalid": parts[11], "line": i + 1}
    return out


def parse_curve(lines, s, e):
    h = find_line(lines, r"START VOTE CURVE", s, e)
    m_row, tp_row, fp_row = (lines[h + k].split() for k in (1, 2, 3))
    assert m_row[0] == "m:" and tp_row[0] == "TP:" and fp_row[0] == "FP:"
    return ([int(x) for x in m_row[1:]], [int(x) for x in tp_row[1:]], [int(x) for x in fp_row[1:]], h + 1, lines[h])


def parse_pool(lines, s, e, name):
    i = find_line(lines, r"^  pool " + re.escape(name) + ":", s, e)
    m = re.search(r"mean dTP (?P<v>[+-]\d+\.\d+) \[(?P<lo>[+-]\d+\.\d+), (?P<hi>[+-]\d+\.\d+)\]", lines[i])
    mv = re.search(r"mean move (?P<v>[+-]\d+\.\d+) \[(?P<lo>[+-]\d+\.\d+), (?P<hi>[+-]\d+\.\d+)\]", lines[i])
    lg = re.search(r"LOGO (\d+/\d+) within (\d+/\d+)", lines[i])
    return {"text": lines[i].strip(), "line": i + 1, "mean_dTP": m.group("v"), "ci95": [m.group("lo"), m.group("hi")],
            "mean_move": mv.group("v") if mv else None, "move_ci95": [mv.group("lo"), mv.group("hi")] if mv else None,
            "logo": lg.group(1) if lg else None, "within": lg.group(2) if lg else None}


def parse_pair_union(lines, s, e, pair):
    h = find_line(lines, r"^  " + re.escape(pair) + r"\s+\[", s, e)
    for i in range(h + 1, min(h + 4, e)):
        if lines[i].strip().startswith("union[all]"):
            m = re.search(r"union\[all\]\s+(?P<v>[+-]\d\.\d+) \[(?P<lo>[+-]\d\.\d+), (?P<hi>[+-]\d\.\d+)\] "
                          r"LOGO (?P<logo>\d/\d) within (?P<within>\d/\d)", lines[i])
            return {**m.groupdict(), "line": i + 1}
    raise KeyError(pair)


def check_close(label, txt_value, json_value, tol):
    if abs(float(txt_value) - float(json_value)) > tol:
        raise AssertionError(f"{label}: text {txt_value} vs json {json_value}")


# ------------------------------------------------------------------------------------------------ vote curves
def curve_file(prov, view, txt_lines, block, txtkey, jsonkey, points, extra=(), arms_for_support=True, gt_total=None):
    s, e = block
    ms, tps, fps, cline, ctitle = parse_curve(txt_lines, s, e)
    jcurve = view["start_curve"]["rows"]
    assert [r["m"] for r in jcurve] == ms and [r["tp"] for r in jcurve] == tps and [r["fp"] for r in jcurve] == fps
    greedy_txt = parse_greedy_lines(txt_lines, s, e, txtkey)
    support_txt = parse_support(txt_lines, s, e)
    rows = []
    for spec in list(points) + [(*x, True) for x in extra]:
        secondary = len(spec) == 10 and spec[-1] is True
        if len(spec) >= 9:
            key, label, gid, arm, kind, reward, lam, seed, steps = spec[:9]
        else:
            key, label, gid, kind, reward = spec
            arm, lam, seed, steps = None, None, None, None
        g = view["greedy"][gid]
        t = greedy_txt[gid]
        assert int(t["btp"]) == g["box_tp"] and int(t["bfp"]) == g["box_fp"], gid
        assert int(t["stp"]) == g["sam_tp"] and int(t["sfp"]) == g["sam_fp"], gid
        check_close(gid + " pq", t["pq"], g["sam_mean_pq"], 0.0006)
        check_close(gid + " dTP", t["dtp"], g["dTP_vs_start_curve"]["value"], 0.051)
        assert int(t["meff"]) == int(g["m_eff"]["value"]), gid
        row = {
            "key": key, "label": label, "kind": kind, "reward": reward, "lambda_false_box_price": lam,
            "train_seed": seed if seed is not None else (g.get("provenance") or {}).get("training_seed"),
            "train_steps": steps, "secondary": secondary, "greedy_id": gid, "k16_arm": arm,
            "box_tp": g["box_tp"], "box_fp": g["box_fp"], "boxes": g["boxes"], "box_fn": g["box_fn"],
            "sam_tp": g["sam_tp"], "sam_fp": g["sam_fp"], "sam_fn": g["sam_fn"],
            "pq": r4(g["sam_mean_pq"]), "pq_display": t["pq"],
            "curve_tp_at_same_fp": r4(g["start_curve_TP_at_greedy_FP"]),
            "dTP": r4(g["dTP_vs_start_curve"]["value"]), "dTP_ci95": [r4(x) for x in g["dTP_vs_start_curve"]["ci95"]],
            "dTP_display": f'{t["dtp"]} [{t["lo"]}, {t["hi"]}]',
            "m_eff": int(g["m_eff"]["value"]), "m_eff_ci95": [int(x) for x in g["m_eff"]["ci95"]],
            "m_eff_agreement": r4(g["m_eff"].get("agreement")),
            "move_vs_start_greedy": r4((g.get("move_vs_start_greedy") or {}).get("value")),
            "move_ci95": [r4(x) for x in (g.get("move_vs_start_greedy") or {}).get("ci95", [])] or None,
            "source": {"file": "RLVR/" + SRC[txtkey], "line": t["line"]},
        }
        if arm and arms_for_support and arm in view["support"]:
            sj, st = view["support"][arm], support_txt[arm]
            check_close(arm + " union", st["union"], sj["union[all]"], 0.0006)
            row.update({"coverage_union16": r4(sj["union[all]"]), "coverage_display": st["union"],
                        "per_sample_recall": r4(sj["per_sample_recall[all]"]), "never_hit": r4(sj["never_hit[all]"]),
                        "boxes_per_sample": r4(sj["boxes_per_sample"]), "invalid_samples": int(sj["invalid_samples"]),
                        "coverage_source": {"file": "RLVR/" + SRC[txtkey], "line": st["line"]}})
        rows.append(row)
    pools = {}
    for name, pj in view["greedy_pools"].items():
        if "skipped" in pj:
            pools[name] = {"skipped": pj["skipped"]}
            continue
        pt = parse_pool(txt_lines, s, e, name)
        check_close(name, pt["mean_dTP"], pj["mean_dTP_vs_start_curve"]["value"], 0.006)
        pools[name] = {"members": pj["members"], "mean_dTP": r4(pj["mean_dTP_vs_start_curve"]["value"]),
                       "ci95": [r4(x) for x in pj["mean_dTP_vs_start_curve"]["ci95"]],
                       "display": f'{pt["mean_dTP"]} [{pt["ci95"][0]}, {pt["ci95"][1]}]',
                       "mean_move_vs_start_greedy": r4(pj["mean_move_vs_start_greedy"]["value"]),
                       "move_display": f'{pt["mean_move"]} [{pt["move_ci95"][0]}, {pt["move_ci95"][1]}]' if pt["mean_move"] else None,
                       "logo_same_sign": pt["logo"], "within_same_sign": pt["within"],
                       "source": {"file": "RLVR/" + SRC[txtkey], "line": pt["line"]}}
    return {
        "curve": jcurve, "best_f1": view["start_curve"]["best_f1"],
        "curve_source": {"file": "RLVR/" + SRC[txtkey], "line": cline, "title": ctitle.strip(),
                         "json": "RLVR/" + SRC[jsonkey]},
        "gt_nuclei": gt_total, "points": rows, "pools": pools,
    }


# ------------------------------------------------------------------------------------------------ crops
def outlines(mask: np.ndarray, gid: int):
    z = np.pad((mask == gid).astype(float), 1)
    gen = contourpy.contour_generator(z=z, name="serial", line_type="Separate")
    polys = []
    for line in gen.lines(0.5):
        pts = np.asarray(line) - 0.5  # padded centre index -> pixel-edge coordinate (0..128)
        polys.append([[round(float(x), 2), round(float(y), 2)] for x, y in pts])
    return sorted(polys, key=len, reverse=True)


def parse_answer(vt, text, size, gt_boxes):
    valid, objs = vt.parse_completion(text, width=1000, height=1000, max_objects=8)
    if not valid:
        return {"valid": False, "objects": []}
    sx, sy = size[0] / 1000, size[1] / 1000
    boxes = vt.to_pixels(objs, size)
    pairs = dict(vt.match_pairs(boxes, gt_boxes))
    out = []
    for i, ((b, p), bp) in enumerate(zip(objs, boxes)):
        ious = [vt.box_iou(bp, g) for g in gt_boxes]
        j = int(np.argmax(ious)) if ious else None
        best = float(max(ious)) if ious else 0.0
        if i in pairs:
            kind = "hit"
        elif best > 0.5:
            kind = "duplicate"  # overlaps a nucleus that another box already claimed
        elif best >= 0.3:
            kind = "near_miss"
        elif best < 0.1:
            kind = "no_nucleus"
        else:
            kind = "weak_overlap"
        out.append({"box_grid1000": [round(v, 4) for v in b], "point_grid1000": [round(v, 4) for v in p],
                    "box_px": [round(v, 3) for v in bp], "point_px": [round(p[0] * sx, 3), round(p[1] * sy, 3)],
                    "hit_gt": pairs.get(i), "best_gt": j, "best_iou": round(best, 4), "kind": kind})
    found = set(pairs.values())
    return {"valid": True, "objects": out, "gt_found": [j in found for j in range(len(gt_boxes))]}


def crop_entry(prov, vt, crops, letter, row_by_id, start_samples, extra_arms, greedy_dirs):
    cid = CROPS[letter]["id"]
    c = crops[cid]
    meta = row_by_id[cid]
    img_rel, mask_rel = f"{DATASET}/{meta['image_path']}", f"{DATASET}/{meta['mask_path']}"
    mask = np.asarray(Image.open(prov.path(mask_rel))).astype(np.int64)
    prov.path(img_rel)
    truncated = set(meta.get("truncated_instance_ids") or [])
    gt = []
    for j, g in enumerate(c["gt"]):
        gt.append({"index": j, "gid": g["gid"], "box_px": g["box"], "area_px": g["area"], "sliver": g["sliver"],
                   "cut_by_crop_edge": g["gid"] in truncated, "outline_px": outlines(mask, g["gid"])})
    entry = {"crop_id": cid, "role": CROPS[letter]["role"], "patient": meta["patient_id"],
             "source_image": meta["source_image_id"], "crop_origin_in_source_px": meta["bbox_xyxy"][:2],
             "size_px": list(c["size"]), "split": meta["split"],
             "files": {"image": f"assets/crop_{letter}.png", "mask": f"assets/crop_{letter}_mask.png",
                       "gt_outlines_512": f"assets/crop_{letter}_gt512.png"},
             "gt": gt, "answers_k16": {}, "greedy": {}}
    gt_boxes = c["gt_boxes"]
    for name, arm in [("start", "s9-h1c128")] + extra_arms:
        rows = {r["id"]: r for r in map(json.loads, prov.path(f"{Q2A}/{arm}/samples.jsonl").read_text().splitlines())}
        prov.path(f"{Q2A}/{arm}/tiles.jsonl")
        answers = [parse_answer(vt, t, c["size"], gt_boxes) for t in rows[cid]["texts"]]
        hits = [sum(1 for a in answers if any(o["hit_gt"] == j for o in a["objects"])) for j in range(len(gt))]
        ref, _ = vt.load_samples(arm, crops) if name != "start" else (start_samples, None)
        assert hits == ref[cid]["hit_counts"], (letter, name, hits, ref[cid]["hit_counts"])
        entry["answers_k16"][name] = {
            "k16_arm": arm, "answers": answers if letter == "A" else None,
            "hit_counts_per_nucleus": hits, "covered": sum(h > 0 for h in hits), "of": len(gt),
            "invalid_answers": sum(not a["valid"] for a in answers),
            "source": {"file": f"RLVR/{Q2A}/{arm}/samples.jsonl", "crop_row": cid}}
        if letter == "A" and name == "start":
            sample_boxes = [[o["box_px"] for o in a["objects"]] for a in answers]
            clusters = vt.cluster(sample_boxes)
            order = sorted(range(len(clusters)), key=lambda i: (-clusters[i]["votes"], i))
            used, label = set(), {}
            for i in order:  # same rule as voting_threshold.label_clusters, keeping the GT index
                best, bj = vt.IOU, None
                for j, gb in enumerate(gt_boxes):
                    if j not in used:
                        v = vt.box_iou(clusters[i]["box"], gb)
                        if v > best:
                            best, bj = v, j
                if bj is not None:
                    used.add(bj)
                label[i] = bj
            assert [label[i] is not None for i in range(len(clusters))] == vt.label_clusters(clusters, gt_boxes)
            entry["vote_clusters_start"] = [{"votes": cl["votes"], "fused_box_px": [round(v, 3) for v in cl["box"]],
                                             "matches_gt": label[i]} for i, cl in enumerate(clusters)]
    for name, gdir in greedy_dirs:
        rows = {r["id"]: r for r in map(json.loads, prov.path(f"{gdir}/completions.jsonl").read_text().splitlines())}
        r = rows[cid]
        ans = parse_answer(vt, r["text"], c["size"], gt_boxes)
        ans.update({"logged_sam": {"tp": int(r["tp"]), "fp": int(r["fp"]), "fn": int(r["fn"]), "pq": r4(r["pq"])},
                    "source": {"file": f"RLVR/{gdir}/completions.jsonl", "crop_row": cid}})
        entry["greedy"][name] = ans
    return entry, mask


def draw_gt512(prov, entry, letter):
    img = Image.open(prov.path(f"{DATASET}/images/{entry['crop_id']}.png")).convert("RGB")
    big = img.resize((512, 512), Image.LANCZOS)
    d = ImageDraw.Draw(big)
    for g in entry["gt"]:
        for poly in g["outline_px"]:
            pts = [(x * 4, y * 4) for x, y in poly]
            d.line(pts + [pts[0]], fill=(255, 221, 51), width=3)
    big.save(ASSETS / f"crop_{letter}_gt512.png", optimize=True)


def demo_window(prov, entry, x0, y0, size=128):
    """Real demo objects (box + point) whose SAM instance came from that one object alone, inside the window."""
    res = json.loads(prov.path(SRC["demo_result"]).read_text())
    inst = np.load(prov.path(SRC["demo_instances"]))
    contrib = {}
    for o in res["objects"]:
        contrib.setdefault(o["instance"], []).append(o)
    out = []
    for o in res["objects"]:
        b = o["box"]
        if not (o.get("point_in_owned_region") and len(contrib[o["instance"]]) == 1):
            continue
        if not (x0 <= b[0] and b[2] <= x0 + size and y0 <= b[1] and b[3] <= y0 + size):
            continue
        sub = inst[y0:y0 + size, x0:x0 + size]
        if (inst == o["instance"]).sum() != (sub == o["instance"]).sum():
            continue  # its mask leaves the window
        out.append({"box_px": [b[0] - x0, b[1] - y0, b[2] - x0, b[3] - y0], "point_px": [o["point"][0] - x0, o["point"][1] - y0],
                    "sam_outline_px": outlines(sub.astype(np.int64), o["instance"]),
                    "sam_area_px": int((sub == o["instance"]).sum())})
    ov = np.asarray(Image.open(prov.path(SRC["demo_overlay"])).convert("RGB"))[y0:y0 + size, x0:x0 + size]
    crop = np.asarray(Image.open(prov.path(f"{DATASET}/images/{entry['crop_id']}.png")).convert("RGB"))
    same = float((ov == crop).all(axis=2).mean())
    return {"what": "Whole-image demo (same SFT start model, greedy, 128 px tiles at stride 96) inside this crop's "
                    "window: each box + point and the outline SAM traced from it. Only objects whose SAM instance "
                    "came from that object alone and lies fully inside the window.",
            "window_in_source_px": [x0, y0, x0 + size, y0 + size], "objects": out,
            "pixel_alignment_check": {"share_of_crop_pixels_identical_to_demo_overlay": round(same, 4),
                                      "note": "overlay = demo input + drawn outlines/points, so identical untouched pixels "
                                              "confirm the crop and the demo window are the same pixels"},
            "source": {"files": ["RLVR/" + SRC["demo_result"], "RLVR/" + SRC["demo_instances"]]}}


# ------------------------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--rlvr-root", required=True, type=Path)
    ap.add_argument("--forbidden-file", type=Path, help="local file (outside the repo) of extra regexes that must not appear")
    args = ap.parse_args()
    root = args.rlvr_root.resolve()
    prov = Prov(root)
    sys.path.insert(0, str(root / Path(SRC["voting_py"]).parent))
    import voting_threshold as vt  # the frozen project analysis script (parser, IoU, matching, vote-NMS)
    prov.path(SRC["voting_py"])
    vt.DATA, vt.Q2A, vt.RUNS = root / DATASET, root / Q2A, root / RUNS
    ASSETS.mkdir(exist_ok=True)

    # ---- 9B start vote curve + Night-1 points (gateA2)
    a2 = json.loads(prov.path(SRC["gateA2_json"]).read_text())
    a2v = a2["blocks"]["main"]["views"]["pooled"]
    a2t = lines_of(prov, "gateA2_txt")
    vc9 = curve_file(prov, a2v, a2t, block_range(a2t, "main"), "gateA2_txt", "gateA2_json", POINTS_9B, POINTS_9B_EXTRA,
                     gt_total=384)
    pairs = {}
    s, e = block_range(a2t, "main")
    for key, pair, meaning in PAIRS_9B:
        pt, pj = parse_pair_union(a2t, s, e, pair), a2v["pairs"][pair]["union[all]"]
        check_close(pair, pt["v"], pj["value"], 0.00006)
        pairs[key] = {"pair": pair, "meaning": meaning, "delta_union16": r4(pj["value"]),
                      "ci95": [r4(x) for x in pj["ci95"]], "display": f'{pt["v"]} [{pt["lo"]}, {pt["hi"]}]',
                      "logo_same_sign": pt["logo"], "within_same_sign": pt["within"],
                      "source": {"file": "RLVR/" + SRC["gateA2_txt"], "line": pt["line"]}}
    vc9.update({
        "what": "Start model's 16-vote curve on the 64 validation crops (384 nuclei), box proxy, plus the single "
                "(greedy) answer of every Night-1 arm and its coverage. Validation only.",
        "how_to_read": "Keep a fused box only if at least m of the start's 16 sampled answers drew it. m = 1 keeps "
                       "everything (most hits, most false alarms); m = 16 keeps only unanimous boxes. A trained "
                       "model's single answer ON this curve only got pickier; ABOVE it (more hits at the same false "
                       "alarms) means real skill. dTP = answer's hits minus the curve's hits at the same false-alarm "
                       "count (linear interpolation between neighbouring m).",
        "start": {"arm": "s9-h1c128", "model": "Qwen3.5-9B + SFT language LoRA (D4 augmentation), 448 px input, "
                                               "checkpoint 128", "sampling": "16 answers per crop at T = 1"},
        "coverage_pairs": pairs,
        "tool": {"report": "run_9b.py --preset gatea --tag gateA2", "sha256": a2["sha256"]},
    })
    (HERE / "vote_curve_9b.json").write_text(json.dumps(vc9, indent=1) + "\n")

    # ---- lambda dial table
    cols = ["order", "key", "label", "reward", "lambda_false_box_price", "train_seed", "train_steps", "greedy_pq",
            "greedy_box_tp", "greedy_box_fp", "greedy_boxes", "coverage_union16", "coverage_union16_exact",
            "per_sample_recall", "boxes_per_sample", "m_eff", "dTP_vs_start_curve", "dTP_ci_low", "dTP_ci_high",
            "greedy_id", "k16_arm", "note"]
    notes = {"rl_l008_s42": "greedy point from a separate evaluation of the final adapter (step 300)",
             "rl_l008_s43": "run crashed at step 292 and was resumed from step 250 to 300",
             "rl_pq_g6x": "PQ reward, not a lambda price; final adapter at step 433 (wall-time stop)",
             "start": "the SFT model every arm starts from"}
    with open(HERE / "lambda_dial.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for i, p in enumerate([p for p in vc9["points"] if not p["secondary"]], 1):
            w.writerow([i, p["key"], p["label"], p["reward"], p["lambda_false_box_price"] or "", p["train_seed"] or "",
                        p["train_steps"], p["pq_display"], p["box_tp"], p["box_fp"], p["boxes"], p["coverage_display"],
                        p["coverage_union16"], p["per_sample_recall"], p["boxes_per_sample"], p["m_eff"], p["dTP"],
                        p["dTP_ci95"][0], p["dTP_ci95"][1], p["greedy_id"], p["k16_arm"], notes.get(p["key"], "")])
    ro = lines_of(prov, "rollouts_txt")
    with open(HERE / "lambda_dial_training.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["contrast", "seed", "steps_window", "delta_boxes_per_answer", "ci_low", "ci_high",
                    "delta_tp_per_answer", "delta_fp_per_answer", "note", "source_line"])
        for tag, contrast, seed in (("d008-s42", "price 0.08 minus 0.25", 42), ("d008-s43", "price 0.08 minus 0.25", 43),
                                    ("d050-s42", "price 0.5 minus 0.25", 42), ("d100-s42", "price 1.0 minus 0.25", 42)):
            i = find_line(ro, r"^  pair " + tag + r"\s")
            m = re.search(r"151-300: boxes (?P<v>[+-]\d\.\d+) \[(?P<lo>[+-]\d\.\d+),(?P<hi>[+-]\d\.\d+)\]; "
                          r"tp (?P<tp>[+-]\d\.\d+) \[[^\]]+\]; fp (?P<fp>[+-]\d\.\d+)", ro[i])
            w.writerow([contrast, seed, "151-300", m["v"], m["lo"], m["hi"], m["tp"], m["fp"],
                        "seed 43 window is 151-292 (run crashed at 292)" if tag == "d008-s43" else "",
                        f"RLVR/{SRC['rollouts_txt']}:{i + 1}"])

    # ---- 224 px weak start (gateA1, identical block in validate4)
    a1 = json.loads(prov.path(SRC["gateA1_9b_json"]).read_text())
    a1t = lines_of(prov, "gateA1_9b_txt")
    v4t = lines_of(prov, "validate4_txt")
    b1, b4 = block_range(a1t, "n4d-224"), block_range(v4t, "n4d-224")
    assert a1t[b1[0]:b1[1]] == v4t[b4[0]:b4[1]], "224 block differs between gateA1 and validate4"
    v224 = a1["blocks"]["n4d-224"]["views"]["pooled"]
    vc224 = curve_file(prov, v224, a1t, b1, "gateA1_9b_txt", "gateA1_9b_json", POINTS_224, gt_total=384)
    st = parse_support(a1t, *b1)["s9-224final"]
    vc224.update({
        "what": "Weak start: the 9B SFT model at 224 px input (a 128 px crop = 7 x 7 visual tokens), its own 16-vote "
                "curve, and the single answers of the 224 px RL runs and the continued-SFT control. Validation only.",
        "start": {"arm": "s9-224final", "coverage_union16_display": st["union"], "coverage_source_line": st["line"]},
        "also_in": {"file": "RLVR/" + SRC["validate4_txt"], "block_lines": [b4[0] + 1, b4[1]]},
        "tool": {"report": "run_9b.py --preset gatea --tag gateA1", "sha256": a1["sha256"]},
    })
    (HERE / "vote_curve_224.json").write_text(json.dumps(vc224, indent=1) + "\n")

    # ---- 27B on the 170-tile suite: UNCONFIRMED
    a7 = json.loads(prov.path(SRC["v170_json"]).read_text())
    a7t = lines_of(prov, "v170_txt")
    b7 = (find_line(a7t, r"^VIEW pooled"), find_line(a7t, r"^\(f\) PAIRED DELTAS"))
    v7 = a7["blocks"]["v170"]["views"]["pooled"]
    start27 = a7["blocks"]["v170"]["start_greedy"]  # the report's own id for the start's greedy answer
    pts27 = [(k, lab, start27 if gid == "<block start_greedy>" else gid, kind, rew) for k, lab, gid, kind, rew in POINTS_27B]
    vc27 = curve_file(prov, v7, a7t, b7, "v170_txt", "v170_json", pts27, gt_total=977)
    for p in vc27["points"]:
        if p["greedy_id"] == start27:
            p["greedy_id"] = "S2@256 start greedy"  # keep the public file free of infrastructure names
    vc27.update({
        "STATUS": "UNCONFIRMED: show only as a hint, always labelled unconfirmed. A box-size check (pre-registered "
                  "Z7) and an independent replicate (Night-2 L1) are pending.",
        "what": "Qwen3.6-27B start S2 (checkpoint 256) on a DIFFERENT validation set: 170 tiles, 977 nuclei, 24 "
                "patient groups, from MoNuSeg + CoNSeP + PUMA. CIs resample the 24 groups.",
        "caveats": ["The start's own single answer already sits +19.6 [-4.0, +43.2] above its vote curve, so 'answer "
                    "minus curve' overstates what RL added; RL's move relative to the start's answer is the "
                    "fairer number (pool move +21.88 [+2.31, +41.35]).",
                    "Different data, model and validation set from the 9B MoNuSeg-64 results."],
        "tool": {"report": "run_v170.py --preset gatea --tag gateA1", "sha256": a7["sha256"]},
    })
    (HERE / "vote_curve_27b_val170_UNCONFIRMED.json").write_text(json.dumps(vc27, indent=1) + "\n")

    # ---- crops (validation only) + assets
    crops = vt.load_crops()
    vrows = {r["id"]: r for r in map(json.loads, prov.path(SRC["validation"]).read_text().splitlines())}
    assert all(r["split"] == "validation" for r in vrows.values()) and len(vrows) == 64
    start_samples, mism = vt.load_samples("s9-h1c128", crops)
    assert not any(mism.values()), mism
    gstatus = a2["blocks"]["main"]["greedy_status"]

    def gdir(gid):
        p = Path(gstatus[gid]["path"])
        return str(p.parent.relative_to(root))

    out_crops = {}
    entryA, _ = crop_entry(prov, vt, crops, "A", vrows, start_samples,
                           [("rl_price025_s42", "q3a-obj025"), ("rl_price025_s43", "q4-obj025-s43-c300-try2")],
                           [("start", gdir("s9-h1c128:final")), ("rl_price025_s42", gdir("q3a-obj025:final")),
                            ("rl_price025_s43", gdir("q4-obj025-s43:step300"))])
    out_crops["A"] = entryA
    entryB, _ = crop_entry(prov, vt, crops, "B", vrows, start_samples, [], [("start", gdir("s9-h1c128:final"))])
    ox, oy = entryB["crop_origin_in_source_px"]
    entryB["pointer_tracer_demo"] = demo_window(prov, entryB, ox, oy)
    out_crops["B"] = entryB
    entryC, _ = crop_entry(prov, vt, crops, "C", vrows, start_samples, [], [("start", gdir("s9-h1c128:final"))])
    out_crops["C"] = entryC
    for letter, entry in out_crops.items():
        shutil.copyfile(prov.path(f"{DATASET}/images/{entry['crop_id']}.png"), ASSETS / f"crop_{letter}.png")
        shutil.copyfile(prov.path(f"{DATASET}/masks/{entry['crop_id']}.png"), ASSETS / f"crop_{letter}_mask.png")
        draw_gt512(prov, entry, letter)
    crops_doc = {
        "what": "Three real 128 px validation crops (MoNuSeg 2018 training archive; 4 held-out patients). Coordinates "
                "are pixels in the crop, 0..128, x right, y down; boxes [x0, y0, x1, y1]. Model answers are written on a "
                "0-1000 grid (box_grid1000) and converted with x * 128 / 1000 (box_px).",
        "kinds": {"hit": "matched one-to-one to a GT box at box IoU > 0.5 (greedy, highest IoU first)",
                  "duplicate": "not matched; box IoU > 0.5 with a nucleus another box already claimed",
                  "near_miss": "not matched; best box IoU with any GT is 0.3-0.5",
                  "weak_overlap": "not matched; best box IoU 0.1-0.3",
                  "no_nucleus": "not matched; best box IoU < 0.1 (no annotated nucleus there)"},
        "box_proxy_note": "These labels use box IoU, the same proxy as the vote-curve analysis. The training reward "
                          "and PQ match SAM masks at mask IoU > 0.5, so logged_sam can differ by a box or so.",
        "crops": out_crops,
        "licence": "Images and masks: MoNuSeg (Kumar et al.), CC BY-NC-SA 4.0, from TCGA slides. See assets/README.md.",
    }
    (HERE / "crops.json").write_text(json.dumps(crops_doc, indent=1) + "\n")

    # ---- whole-image demo
    chk = json.loads(prov.path(SRC["demo_check"]).read_text())
    res = json.loads(prov.path(SRC["demo_result"]).read_text())
    sc = chk["score_vs_full_reference_mask"]
    assert vrows and any(r["source_image_id"] == "TCGA-B0-5710-01Z-00-DX1" for r in vrows.values())
    demo = {
        "what": "The 9B SFT start model (448 px input, checkpoint 128) run tile by tile over one whole 1000 x 1000 "
                "validation image, then stitched; scored against the image's full reference mask.",
        "image": "TCGA-B0-5710-01Z-00-DX1 (validation patient TCGA-B0-5710)",
        "model": res["model"]["name"], "decoding": chk["decoding"]["kind"],
        "tiles": chk["tiles"], "tile_px": int(res["tiling"]["crop"]), "stride_px": int(res["tiling"]["stride"]),
        "objects_before_stitch": chk["objects"], "invalid_answers": chk["invalid_answers"],
        "tiles_with_8_objects": chk["tiles_with_8_objects"],
        "found": chk["count"], "gt_nuclei": chk["gt_count"], "tp": sc["tp"], "fp": sc["fp"], "fn": sc["fn"],
        "matched_iou_sum": sc["iou_sum"], "sq": sc["sq"], "dq": sc["dq"], "pq": sc["pq"],
        "precision": sc["precision"], "recall": sc["recall"],
        "seconds": {"answers": round(chk["timings"]["answers_seconds"], 1), "sam": round(chk["timings"]["sam_seconds"], 1),
                    "total": round(chk["timings"]["total_seconds"], 1)},
        "gpu": chk["answers"]["gpu"], "limitations": res["limitations"],
        "worked_pq": {"dq": "TP / (TP + FP/2 + FN/2) = 283 / (283 + 15 + 38) = 283 / 336",
                      "sq": "sum of matched IoU / TP = 207.0486 / 283",
                      "pq": "SQ x DQ = 207.0486 / 336"},
        "overlay": {"file": "assets/demo_whole_overlay.jpg", "shows": "SAM outlines (coloured) and the model's points "
                    "(white dots); 'N nuclei' label top left", "encoding": "JPEG q90 4:4:4 copy of the 1000 x 1000 PNG"},
        "source": {"files": ["RLVR/" + SRC["demo_check"], "RLVR/" + SRC["demo_result"]]},
    }
    assert abs(sc["iou_sum"] / sc["tp"] - sc["sq"]) < 6e-5 and abs(sc["tp"] / (sc["tp"] + sc["fp"] / 2 + sc["fn"] / 2) - sc["dq"]) < 6e-5
    assert abs(sc["sq"] * sc["dq"] - sc["pq"]) < 1e-4
    (HERE / "demo_whole_image.json").write_text(json.dumps(demo, indent=1) + "\n")
    Image.open(prov.path(SRC["demo_overlay"])).convert("RGB").save(
        ASSETS / "demo_whole_overlay.jpg", quality=90, subsampling=0, optimize=True)

    # ---- journey table
    pilot = json.loads(prov.path(SRC["pilot"]).read_text())
    over = json.loads(prov.path(SRC["overnight"]).read_text())
    finals, alls = [], []

    def walk(x, run, path):
        if isinstance(x, dict):
            dg = x.get("instance_diagnostics")
            if dg and dg.get("total_gt_count") == 384:
                rec = (run, path, x["mean_pq"], dg["total_tp"], dg["total_pred_count"] / 64)
                alls.append(rec)
                if path.endswith(".after"):
                    finals.append(rec)
            for k, v in x.items():
                walk(v, run, path + "." + k)
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, run, path + f"[{i}]")
    for rr in over["runs"]:
        walk(rr.get("result", {}), rr["name"], "")
    sft = json.loads(prov.path(SRC["sft_table"]).read_text())
    sftv = {(r["model_label"], r["augmentation"]): r["display_values"] for r in sft["rows"]}
    orc = json.loads(prov.path(SRC["oracle"]).read_text())["tiny"]
    g224 = v224["greedy"]
    g6 = json.loads(prov.path(SRC["g6x_summary"]).read_text())
    rp = prov.path(SRC["report_1113"]).read_text()
    mech = prov.path(SRC["mechanism_1113"]).read_text()
    for needle, text in (("(19.7%) is never pointed at in any of the 8 samples", rp), ("0.3 TP and 0.7 FP per extra box", rp),
                         ("| One extra object brings ΔTP / ΔFP | **0.30 / 0.70**", mech), ("**19.7 %**", mech),
                         ("| Reward per extra object (within group) | **+0.003**", mech)):
        assert needle in text, needle
    j = [
        ["2026-09-27", "start", "Project starts: an RL-trained vision-language model that writes box + point prompts for a frozen SAM", "", "", "", "", "", "first working session (session log date)"],
        ["2026-10-09", "rl_from_scratch_pilot", "RL (GRPO, groups of 2) straight from the base model, 50 steps", "Qwen2.5-VL-7B", "16 pilot crops", "PQ before -> after",
         f'{pilot["before"]["mean_pq"]:.3f} -> {pilot["after"]["mean_pq"]:.3f}', "", "RLVR/" + SRC["pilot"]],
        ["2026-10-16", "rl_from_scratch_overnight", "Overnight RL from the base models (4 runs, final adapters)", "Qwen2.5-VL-7B / 32B", "64 validation crops, 384 nuclei",
         "best final PQ; most nuclei matched",
         f'{max(r[2] for r in finals):.3f}; {max(r[3] for r in finals)} of 384',
         f'objects per image at the end {min(r[4] for r in finals):.2f}-{max(r[4] for r in finals):.2f} (real: 6.0 per crop); '
         f'best of all {len(alls)} evaluations (incl. mid-training): PQ {max(r[2] for r in alls):.3f}, {max(r[3] for r in alls)} matched',
         "RLVR/" + SRC["overnight"]],
        ["2026-10-17", "sft_teaches_format", "Supervised fine-tuning (SFT) on true boxes + points, 512 steps, D4 flips/rotations", "Qwen3.5-9B", "64 validation crops",
         "PQ before -> after SFT", f'{sftv[("Qwen3.5-9B", "none")]["pq_before"]:.3f} -> {sftv[("Qwen3.5-9B", "d4")]["pq_final"]:.3f}',
         f'{sftv[("Qwen3.5-9B", "d4")]["tp_final"]} of 384 matched', "RLVR/" + SRC["sft_table"]],
        ["2026-10-17", "sft_teaches_format", "Same SFT recipe", "Qwen3.6-27B", "64 validation crops", "PQ before -> after SFT",
         f'{sftv[("Qwen3.6-27B", "none")]["pq_before"]:.3f} -> {sftv[("Qwen3.6-27B", "d4")]["pq_final"]:.3f}',
         f'{sftv[("Qwen3.6-27B", "d4")]["tp_final"]} of 384 matched', "RLVR/" + SRC["sft_table"]],
        ["2026-10-20", "resolution", "Feed the crop at 448 px instead of 224 px (SFT, checkpoint 128)", "Qwen3.5-9B", "64 validation crops", "PQ (greedy)",
         f'{a2v["greedy"]["s9-h1c128:final"]["sam_mean_pq"]:.3f}', f'vs {sftv[("Qwen3.5-9B", "d4")]["pq_final"]:.3f} at 224 px; '
         f'unmerged adapter eval at step 128: {a2v["greedy"]["s9-h1c128:unmerged_sft_step128"]["sam_mean_pq"]:.3f}', "RLVR/" + SRC["gateA2_txt"]],
        ["2026-10-20", "ceiling", "Oracle: true boxes + points -> frozen SAM2.1-tiny", "SAM2.1-tiny", "64 validation crops", "PQ ceiling",
         f'{orc["macro_pq"]:.3f}', f'{orc["tp"]} of {orc["gt"]} matched', "RLVR/" + SRC["oracle"]],
        ["2026-10-20", "grpo_vs_sft", "RL (PQ reward, G2; group of 8) vs the same amount of continued SFT (C1), 224 px", "Qwen3.5-9B", "64 validation crops",
         "PQ at step 200 / 400",
         f'RL {g224["g2-224:step200"]["sam_mean_pq"]:.3f} / {g224["g2-224:step400"]["sam_mean_pq"]:.3f}; SFT {g224["c1-224:step200"]["sam_mean_pq"]:.3f} / {g224["c1-224:step400"]["sam_mean_pq"]:.3f}',
         f'step 400 box hits {g224["g2-224:step400"]["box_tp"]} vs {g224["c1-224:step400"]["box_tp"]}, false alarms {g224["g2-224:step400"]["box_fp"]} vs {g224["c1-224:step400"]["box_fp"]}',
         "RLVR/" + SRC["gateA1_9b_txt"]],
        ["2026-11-13", "mechanism", "Why RL cuts false alarms but finds no new nuclei (re-scored training rollouts, 8 tries each)", "Qwen3.6-27B (3-dataset mix)", "3-dataset training mix",
         "never hit in any of 8 tries; value of one extra box", "19.7%; 0.30 hits + 0.70 false alarms (reward +0.003)",
         "October GRPO runs on MoNuSeg alone (9B and 27B): 26%; 0.18 / 0.82", "RLVR/" + SRC["report_1113"] + " + mechanism/MECHANISM.md"],
        ["2026-11-27", "night1", "Night 1: the 16-vote curve, the price dial, matched SFT controls", "Qwen3.5-9B", "64 validation crops",
         "start PQ; start coverage", f'{a2v["greedy"]["s9-h1c128:final"]["sam_mean_pq"]:.3f}; {a2v["support"]["s9-h1c128"]["union[all]"]:.3f}',
         "see vote_curve_9b.json and lambda_dial.csv", "RLVR/" + SRC["gateA2_txt"]],
    ]
    assert g6["optimizer_steps"] == 433
    with open(HERE / "journey.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "beat", "what", "model", "data", "metric", "value", "detail", "source"])
        w.writerows(j)

    # ---- provenance + public-safety scan
    (HERE / "provenance.json").write_text(json.dumps({
        "built_by": "data/build_facts.py", "paths_relative_to": "the RLVR project folder (cited as RLVR/...)",
        "source_files": prov.files, "test_set_opened": False}, indent=1, sort_keys=False) + "\n")
    patterns = list(FORBIDDEN)
    if args.forbidden_file:
        patterns += [ln.strip() for ln in args.forbidden_file.read_text().splitlines() if ln.strip()]
    texts = list(HERE.glob("*.json")) + list(HERE.glob("*.csv")) + list(EPISODE.glob("*.md")) + list(ASSETS.glob("*.md"))
    bad = []
    for p in texts:
        text = p.read_text()
        for k, pat in enumerate(patterns):
            if re.search(pat, text, flags=re.IGNORECASE):
                bad.append((str(p.relative_to(EPISODE)), "generic" if k < len(FORBIDDEN) else f"local pattern #{k - len(FORBIDDEN) + 1}"))
    if bad:
        raise SystemExit(f"public-safety scan failed: {bad}")
    print(f"public-safety scan: {len(texts)} files clean against {len(patterns)} patterns")
    print("wrote", sorted(x.name for x in HERE.iterdir() if x.suffix in (".json", ".csv")))
    print("assets", sorted(x.name for x in ASSETS.iterdir()))
    print("pixel alignment crop B vs demo overlay:",
          entryB["pointer_tracer_demo"]["pixel_alignment_check"]["share_of_crop_pixels_identical_to_demo_overlay"],
          "objects:", len(entryB["pointer_tracer_demo"]["objects"]))


if __name__ == "__main__":
    main()
