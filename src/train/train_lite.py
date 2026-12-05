# python -m src.train.train_lite unet --manifest v1.0 --epochs 15 --save checkpoints/unet.pt

import argparse
import csv
import time
from pathlib import Path

import torch
import torch.nn as nn
from torch.utils.data import DataLoader

from src.data.config import MANIFEST_DIR
from src.data.dataset import ManifestSyntheticDataset
from src.eval.metrics import psnr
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


def make_loader(split, manifest, batch_size, shuffle):
    path = Path(MANIFEST_DIR).parent / manifest / f"{split}.jsonl"
    ds = ManifestSyntheticDataset(path, patches_per_row=1)
    return DataLoader(ds, batch_size=batch_size, shuffle=shuffle, num_workers=0)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("model", choices=list(MODELS))
    p.add_argument("--manifest", default="v1.0")
    p.add_argument("--epochs", type=int, default=15)
    p.add_argument("--batch-size", type=int, default=2)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--max-batches", type=int, default=0, help="0 = use full loader")
    p.add_argument("--save", default="")
    p.add_argument("--log-csv", default="", help="append epoch train/val losses here")
    p.add_argument("--run-id", default="", help="label in log-csv (default = model name)")
    args = p.parse_args()

    torch.set_num_threads(max(1, torch.get_num_threads()))
    device = torch.device("cpu")
    model = MODELS[args.model]().to(device)
    opt = torch.optim.Adam(model.parameters(), lr=args.lr)
    loss_fn = nn.L1Loss()

    train_ld = make_loader("train", args.manifest, args.batch_size, True)
    val_ld = make_loader("val", args.manifest, args.batch_size, False)

    best_val = 1e9
    best_state = None
    t0 = time.time()
    run_id = args.run_id or args.model
    history = []

    for ep in range(1, args.epochs + 1):
        model.train()
        tr = 0.0
        n = 0
        for i, (deg, clean) in enumerate(train_ld):
            if args.max_batches and i >= args.max_batches:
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
        vl = 0.0
        vp = 0.0
        m = 0
        with torch.no_grad():
            for i, (deg, clean) in enumerate(val_ld):
                if args.max_batches and i >= args.max_batches:
                    break
                deg, clean = deg.to(device), clean.to(device)
                out = model(deg)
                vl += loss_fn(out, clean).item()
                vp += psnr(out, clean)
                m += 1
        vl /= max(m, 1)
        vp /= max(m, 1)
        print(f"{args.model} ep {ep}/{args.epochs} trainL1={tr:.4f} valL1={vl:.4f} valPSNR={vp:.2f}")
        history.append(
            {
                "model": run_id,
                "epoch": ep,
                "train_l1": round(tr, 5),
                "val_l1": round(vl, 5),
                "val_psnr": round(vp, 3),
            }
        )

        if vl < best_val:
            best_val = vl
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}

    if best_state is not None:
        model.load_state_dict(best_state)
    if args.save:
        Path(args.save).parent.mkdir(parents=True, exist_ok=True)
        torch.save(model.state_dict(), args.save)
        print("saved best val checkpoint", args.save)
    if args.log_csv and history:
        log_path = Path(args.log_csv)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        write_header = not log_path.is_file()
        with open(log_path, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["model", "epoch", "train_l1", "val_l1", "val_psnr"])
            if write_header:
                w.writeheader()
            w.writerows(history)
        print("appended loss log", log_path)
    print(f"done in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
