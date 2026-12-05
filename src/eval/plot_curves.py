# python -m src.eval.plot_curves --csv runs/first_pass_loss_curves.csv --out docs/report/figures/loss_curves_all5.png

import argparse
import csv
from collections import defaultdict
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--csv", default="runs/first_pass_loss_curves.csv")
    p.add_argument("--out", default="docs/report/figures/loss_curves_all5.png")
    args = p.parse_args()

    import matplotlib.pyplot as plt

    rows = list(csv.DictReader(open(args.csv, encoding="utf-8")))
    by_model = defaultdict(list)
    for r in rows:
        by_model[r["model"]].append(r)

    models = sorted(by_model.keys())
    n = len(models)
    cols = min(3, n)
    rows_n = (n + cols - 1) // cols
    fig, axes = plt.subplots(rows_n, cols, figsize=(4.2 * cols, 3.2 * rows_n), squeeze=False)

    for i, name in enumerate(models):
        ax = axes[i // cols][i % cols]
        data = sorted(by_model[name], key=lambda r: int(r["epoch"]))
        ep = [int(r["epoch"]) for r in data]
        ax.plot(ep, [float(r["train_l1"]) for r in data], label="train L1")
        ax.plot(ep, [float(r["val_l1"]) for r in data], label="val L1")
        ax.set_title(name)
        ax.set_xlabel("epoch")
        ax.set_ylabel("L1")
        ax.legend(fontsize=8)
        ax.grid(True, alpha=0.3)

    for j in range(n, rows_n * cols):
        axes[j // cols][j % cols].axis("off")

    fig.suptitle("First-pass train/val L1 (8 epochs, same config)", fontsize=11)
    fig.tight_layout()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=140)
    print("wrote", out)


if __name__ == "__main__":
    main()
