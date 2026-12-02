# rebuild v1.0 jsonl from the txt id lists
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "manifests" / "v1.0"

TRAIN_DEG = [
    ["noise"],
    ["blur"],
    ["low_light"],
    ["noise", "blur"],
    ["noise", "low_light"],
    ["blur"],
    ["noise"],
    ["low_light"],
]
VAL_DEG = [["noise"], ["blur"], ["low_light"], ["noise", "blur"], ["noise", "low_light"]]
TEST_DEG = [
    ["noise"],
    ["blur"],
    ["low_light"],
    ["noise", "blur"],
    ["noise", "low_light"],
    ["blur"],
    ["noise"],
    ["low_light"],
    ["noise", "blur"],
    ["low_light"],
    ["noise"],
    ["blur"],
    ["noise", "low_light"],
    ["noise"],
    ["low_light", "blur"],  # held-out — test only
]


def read_ids(name):
    ids = []
    for line in (ROOT / name).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            ids.append(line.zfill(4))
    return ids


def write_jsonl(split, ids, degs):
    path = ROOT / f"{split}.jsonl"
    with open(path, "w", encoding="utf-8") as f:
        for i, sid in enumerate(ids):
            row = {
                "sample_id": f"{split[:2]}_{i+1:03d}",
                "div2k_id": sid,
                "degradations": degs[i % len(degs)],
            }
            if split != "test" and set(row["degradations"]) >= {"low_light", "blur"}:
                raise SystemExit("leak in " + split)
            f.write(json.dumps(row) + "\n")
    print("wrote", path, len(ids), "rows")


def main():
    write_jsonl("train", read_ids("train.txt"), TRAIN_DEG)
    write_jsonl("val", read_ids("val.txt"), VAL_DEG)
    write_jsonl("test", read_ids("test.txt"), TEST_DEG)
    meta = {
        "version": "1.0",
        "note": "Used DIV2K valid HR (100 imgs) split 70/15/15 — train zip too slow at home.",
        "source": "https://data.vision.ee.ethz.ch/cvl/DIV2K/ (HF mirror Anbinh93/diffIQA)",
        "patch_size": 128,
        "seeds": {"global": 82610, "noise": 82611, "blur": 82612, "low_light": 82613},
        "held_out_combo_test_only": ["low_light", "blur"],
        "n_train": len(read_ids("train.txt")),
        "n_val": len(read_ids("val.txt")),
        "n_test": len(read_ids("test.txt")),
    }
    (ROOT / "meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    print("meta ok")


if __name__ == "__main__":
    main()