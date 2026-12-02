# python -m src.data.audit_leakage

from pathlib import Path

from src.data.manifest_io import has_held_out_combo, load_jsonl


def check_folder(folder):
    bad = 0
    for name in ("train.jsonl", "val.jsonl"):
        for row in load_jsonl(folder / name):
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
        print(f"PASS: {name} no low_light+blur in train/val")


if __name__ == "__main__":
    main()