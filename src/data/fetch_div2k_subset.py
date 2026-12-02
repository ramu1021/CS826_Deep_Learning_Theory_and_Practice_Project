# Download only needed DIV2K train PNGs from HF parquet (academic use).
# python -m src.data.fetch_div2k_subset

import io
from pathlib import Path

import pyarrow.parquet as pq
from huggingface_hub import hf_hub_download
from PIL import Image

ROOT = Path(__file__).resolve().parents[2] / "data" / "div2k"
OUT = ROOT / "DIV2K_train_HR"
REPO = "bdanko/DIV2K_train_HR"
NEED = {f"{i:04d}" for i in list(range(1, 29)) + list(range(30, 42)) + list(range(50, 58))}


def save_from_parquet(path, want):
    table = pq.read_table(path)
    saved = 0
    ids = table.column("id").to_pylist()
    images = table.column("image").to_pylist()
    for sid, img_obj in zip(ids, images):
        sid = str(sid).zfill(4)
        if sid not in want:
            continue
        if isinstance(img_obj, dict) and "bytes" in img_obj:
            img = Image.open(io.BytesIO(img_obj["bytes"])).convert("RGB")
        else:
            continue
        img.save(OUT / f"{sid}.png")
        print("saved", sid)
        want.discard(sid)
        saved += 1
        if not want:
            break
    return saved


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    have = {p.stem for p in OUT.glob("*.png")}
    want = set(NEED) - have
    print("have", len(have & NEED), "need", len(want))
    if not want:
        print("all needed train ids ready")
        return

    # first shards cover low ids — enough for our subset
    for i in range(8):
        if not want:
            break
        name = f"data/train-{i:05d}-of-00008.parquet"
        print("downloading", name)
        local = hf_hub_download(REPO, name, repo_type="dataset", local_dir=str(ROOT / "_hf_train"))
        save_from_parquet(local, want)
        print("still missing", len(want))
    print("done. missing:", sorted(want))


if __name__ == "__main__":
    main()