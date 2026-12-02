import json
from pathlib import Path

from .config import HELD_OUT_COMBO, TRAIN_JSONL, VAL_JSONL


def load_jsonl(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def has_held_out_combo(row):
    d = set(row.get("degradations", []))
    return set(HELD_OUT_COMBO) <= d


def audit_no_leakage():
    bad = 0
    for split_file in (TRAIN_JSONL, VAL_JSONL):
        for row in load_jsonl(split_file):
            if has_held_out_combo(row):
                bad += 1
    return bad