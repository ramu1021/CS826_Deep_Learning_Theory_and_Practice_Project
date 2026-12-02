"""CLI: python -m src.data.audit_leakage"""

from src.data.manifest_io import audit_no_leakage


def main() -> None:
    n = audit_no_leakage()
    if n != 0:
        raise SystemExit(f"FAIL: {n} train/val rows contain held-out low_light+blur")
    print("PASS: no held-out compound in train/val (v0.1)")


if __name__ == "__main__":
    main()