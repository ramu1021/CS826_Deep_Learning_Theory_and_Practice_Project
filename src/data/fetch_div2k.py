# Academic research copy of DIV2K via Hugging Face mirror (same images as ETH site).
# python -m src.data.fetch_div2k

import zipfile
from pathlib import Path

from huggingface_hub import hf_hub_download

ROOT = Path(__file__).resolve().parents[2] / "data" / "div2k"
REPO = "Anbinh93/diffIQA"


def unzip(zip_path, dest):
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "r") as z:
        z.extractall(dest)
    print("extracted", zip_path.name, "->", dest)


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    print("Downloading DIV2K (academic use only). This can take a few minutes...")

    valid_zip = hf_hub_download(
        repo_id=REPO,
        filename="DIV2K/DIV2K_valid_HR.zip",
        repo_type="dataset",
        local_dir=str(ROOT / "_hf"),
    )
    train_zip = hf_hub_download(
        repo_id=REPO,
        filename="DIV2K/DIV2K_train_HR.zip",
        repo_type="dataset",
        local_dir=str(ROOT / "_hf"),
    )

    unzip(Path(valid_zip), ROOT)
    unzip(Path(train_zip), ROOT)

    n_train = len(list((ROOT / "DIV2K_train_HR").glob("*.png"))) if (ROOT / "DIV2K_train_HR").is_dir() else 0
    n_valid = len(list((ROOT / "DIV2K_valid_HR").glob("*.png"))) if (ROOT / "DIV2K_valid_HR").is_dir() else 0
    # some zips extract nested
    if n_train == 0:
        nested = list(ROOT.rglob("DIV2K_train_HR"))
        print("train folders found:", nested)
    print(f"PNG counts train={n_train} valid={n_valid}")
    print("done. Source mirror: HuggingFace Anbinh93/diffIQA (official DIV2K academic data)")


if __name__ == "__main__":
    main()