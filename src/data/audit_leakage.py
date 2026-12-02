# python -m src.data.audit_leakage

from pathlib import Path

from src.data.manifest_io import audit_no_leakage, load_jsonl, has_held_out_combo


def check_folder(folder):
    train = folder / "train.jsonl"
    val = folder / "val.jsonl"
    bad = 0
    for path in (train, val):
        for row in load_jsonl(path):
            if has_held_out_combo(row):
                bad += 1
    return bad


def main():
    root = Path("src/data/manifests")
    for name in ("v0.1", "v1.0"):
        folder = root / name
        if not (folder / "train.jsonl").is_file():
            continue
        n = check_folder(folder)
        if n != 0:
            raise SystemExit(f"FAIL {name}: {n} train/val rows have low_light+blur")
        print(f"PASS: {name} no held-out compound in train/val")


if __name__ == "__main__":
    main()