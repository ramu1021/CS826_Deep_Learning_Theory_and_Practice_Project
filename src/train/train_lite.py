# python -m src.train.train_lite unet --manifest v1.0 --epochs 5 --max-batches 4

import argparse
from pathlib import Path

import torch
import torch.nn as nn
from torch.utils.data import DataLoader

from src.data.config import MANIFEST_DIR
from src.data.dataset import ManifestSyntheticDataset
from src.eval.metrics import psnr
from src.models.mprnet_lite.model import MPRNetLite
from src.models.unet.model import UNetLite

MODELS = {"unet": UNetLite, "mprnet": MPRNetLite}


def loader(split, manifest, batch_size):
    path = Path(MANIFEST_DIR).parent / manifest / f"{split}.jsonl"
    ds = ManifestSyntheticDataset(path)
    return DataLoader(ds, batch_size=batch_size, shuffle=(split == "train"))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("model", choices=list(MODELS))
    p.add_argument("--manifest", default="v1.0")
    p.add_argument("--epochs", type=int, default=3)
    p.add_argument("--batch-size", type=int, default=2)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--max-batches", type=int, default=4)
    p.add_argument("--save", default="")
    args = p.parse_args()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = MODELS[args.model]().to(device)
    opt = torch.optim.Adam(model.parameters(), lr=args.lr)
    loss_fn = nn.L1Loss()
    train_ld = loader("train", args.manifest, args.batch_size)
    val_ld = loader("val", args.manifest, args.batch_size)

    for ep in range(1, args.epochs + 1):
        model.train()
        tr = 0.0
        n = 0
        for i, (deg, clean) in enumerate(train_ld):
            if i >= args.max_batches:
                break
            deg, clean = deg.to(device), clean.to(device)
            opt.zero_grad()
            loss = loss_fn(model(deg), clean)
            loss.backward()
            opt.step()
            tr += loss.item()
            n += 1
        tr /= max(n, 1)

        model.eval()
        vl, vp = 0.0, 0.0
        m = 0
        with torch.no_grad():
            for i, (deg, clean) in enumerate(val_ld):
                if i >= args.max_batches:
                    break
                deg, clean = deg.to(device), clean.to(device)
                out = model(deg)
                vl += loss_fn(out, clean).item()
                vp += psnr(out, clean)
                m += 1
        vl /= max(m, 1)
        vp /= max(m, 1)
        print(f"ep {ep} train L1={tr:.4f} val L1={vl:.4f} val PSNR={vp:.2f}")

    if args.save:
        Path(args.save).parent.mkdir(parents=True, exist_ok=True)
        torch.save(model.state_dict(), args.save)
        print("saved", args.save)


if __name__ == "__main__":
    main()