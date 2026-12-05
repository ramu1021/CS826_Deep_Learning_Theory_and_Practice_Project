# python -m src.eval.qual_grid --manifest v1.0 --ids te_001 te_004 te_015

import argparse
from pathlib import Path

import torch

from src.data.config import MANIFEST_DIR
from src.data.dataset import ManifestSyntheticDataset
from src.data.manifest_io import load_jsonl
from src.models.autoencoder.model import ConvAutoencoderLite
from src.models.dncnn.model import DnCNNLite
from src.models.mprnet_lite.model import MPRNetLite
from src.models.restormer_lite.model import RestormerLite
from src.models.unet.model import UNetLite

MODELS = {
    "autoencoder": ConvAutoencoderLite,
    "dncnn": DnCNNLite,
    "unet": UNetLite,
    "mprnet": MPRNetLite,
    "restormer": RestormerLite,
}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", default="v1.0")
    p.add_argument("--ckpt-dir", default="checkpoints")
    p.add_argument("--ids", nargs="+", default=["te_001", "te_004", "te_015"])
    p.add_argument("--out", default="docs/report/figures/qual_all5.png")
    args = p.parse_args()

    import matplotlib.pyplot as plt
    import numpy as np

    root = Path(MANIFEST_DIR).parent / args.manifest
    rows = load_jsonl(root / "test.jsonl")
    id_to_idx = {r["sample_id"]: i for i, r in enumerate(rows)}
    ds = ManifestSyntheticDataset(root / "test.jsonl", patches_per_row=1)

    device = torch.device("cpu")
    models = {}
    for name, factory in MODELS.items():
        m = factory().to(device)
        ckpt = Path(args.ckpt_dir) / f"{name}_v1.pt"
        if ckpt.is_file():
            m.load_state_dict(torch.load(ckpt, map_location=device))
        m.eval()
        models[name] = m

    names = list(MODELS.keys())
    n_ids = len(args.ids)
    # columns: degraded | clean | 5 models
    n_cols = 2 + len(names)
    fig, axes = plt.subplots(n_ids, n_cols, figsize=(2.0 * n_cols, 2.1 * n_ids))
    if n_ids == 1:
        axes = [axes]

    def show(ax, tensor, title=""):
        img = tensor.detach().cpu().clamp(0, 1).permute(1, 2, 0).numpy()
        ax.imshow(np.clip(img, 0, 1))
        ax.set_title(title, fontsize=8)
        ax.axis("off")

    with torch.no_grad():
        for r, sid in enumerate(args.ids):
            idx = id_to_idx[sid]
            deg, clean = ds[idx]
            deg_b = deg.unsqueeze(0)
            show(axes[r][0], deg, f"{sid} degraded")
            show(axes[r][1], clean, "clean")
            for c, name in enumerate(names):
                out = models[name](deg_b)[0]
                show(axes[r][2 + c], out, name)

    fig.suptitle("Qualitative: frozen v1.0 checkpoints (te_001 noise, te_004 noise+blur, te_015 held-out)", fontsize=10)
    fig.tight_layout()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=130)
    print("wrote", out)


if __name__ == "__main__":
    main()
