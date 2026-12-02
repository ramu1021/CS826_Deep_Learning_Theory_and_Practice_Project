# Academic use only: https://data.vision.ee.ethz.ch/cvl/DIV2K/
# python -m src.data.download_div2k

from pathlib import Path

from .div2k import DEFAULT_DIV2K_ROOT, dataset_available

URL_TRAIN = "https://data.vision.ee.ethz.ch/cvl/DIV2K/DIV2K_train_HR.zip"
URL_VALID = "https://data.vision.ee.ethz.ch/cvl/DIV2K/DIV2K_valid_HR.zip"


def main():
    print("DIV2K is for academic research. Write download date in docs/CHECKLISTS.md")
    print("Train zip:", URL_TRAIN)
    print("Valid zip:", URL_VALID)
    print("Unzip into:", DEFAULT_DIV2K_ROOT)
    DEFAULT_DIV2K_ROOT.mkdir(parents=True, exist_ok=True)
    train = DEFAULT_DIV2K_ROOT / "DIV2K_train_HR"
    n = len(list(train.glob("*.png"))) if train.is_dir() else 0
    print(f"PNG in train folder: {n}")
    if dataset_available():
        print("OK — loader will use real images.")
    else:
        print("No PNGs yet — we use random patches for smoke until Ashwini/team unzip.")


if __name__ == "__main__":
    main()