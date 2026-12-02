# Academic use: https://data.vision.ee.ethz.ch/cvl/DIV2K/
# Faster copy we used: python -m src.data.fetch_div2k

from .div2k import DEFAULT_DIV2K_ROOT, dataset_available


def main():
    print("DIV2K is for academic research only.")
    print("Try: python -m src.data.fetch_div2k")
    print("Folder:", DEFAULT_DIV2K_ROOT)
    print("Images ready:", dataset_available())


if __name__ == "__main__":
    main()