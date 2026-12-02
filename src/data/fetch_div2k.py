# Download DIV2K zips from HF mirror (same academic dataset).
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
    print("unzipped", zip_path.name)


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    print("Downloading DIV2K (academic use only)...")
    valid_zip = hf_hub_download(
        repo_id=REPO,
        filename="DIV2K/DIV2K_valid_HR.zip",
        repo_type="dataset",
        local_dir=str(ROOT / "_hf"),
    )
    unzip(Path(valid_zip), ROOT)
    valid = ROOT / "DIV2K_valid_HR"
    n = len(list(valid.glob("*.png"))) if valid.is_dir() else 0
    print("valid HR png count:", n)


if __name__ == "__main__":
    main()