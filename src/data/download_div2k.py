# Prefer: python -m src.data.fetch_div2k
# Official site (slow from some networks): https://data.vision.ee.ethz.ch/cvl/DIV2K/

from .div2k import DEFAULT_DIV2K_ROOT, dataset_available


def main():
    print("Academic research only.")
    print("Fast path used in this project: python -m src.data.fetch_div2k")
    print("Folder:", DEFAULT_DIV2K_ROOT)
    print("Ready:" if dataset_available() else "Not ready yet:", dataset_available())


if __name__ == "__main__":
    main()