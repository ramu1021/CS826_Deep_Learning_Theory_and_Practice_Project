# python -m src.eval.compare --manifest v1.0

import argparse
import csv
import json
import time
from pathlib import Path

import torch
from torch.utils.data import DataLoader

from src.data.config import HELD_OUT_COMBO, MANIFEST_DIR
from src.data.dataset import ManifestSyntheticDataset
from src.data.manifest_io import has_held_out_combo, load_jsonl
from src.eval.metrics import count_params, psnr, ssim_simple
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

# Subgroups for issue #23 (same frozen test, split by degradation type)
SUBGROUP_KEYS = (
    "noise_only",
    "blur_only",
    "low_light_only",
    "seen_compound",
    "held_out",
)


def subgroup_of(row):
    d = tuple(sorted(row.get("degradations", [])))
    held = tuple(sorted(HELD_OUT_COMBO))
    if d == ("noise",):
        return "noise_only"
    if d == ("blur",):
        return "blur_only"
    if d == ("low_light",):
        return "low_light_only"
    if set(d) >= set(held):
        return "held_out"
    if len(d) >= 2:
        return "seen_compound"
    return "other"


def _mean(xs):
    return round(sum(xs) / len(xs), 4) if xs else ""


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", default="v1.0")
    p.add_argument("--ckpt-dir", default="checkpoints")
    p.add_argument("--out", default="runs/comparison.csv")
    p.add_argument("--out-subgroups", default="runs/comparison_subgroups.csv")
    args = p.parse_args()

    device = torch.device("cpu")
    root = Path(MANIFEST_DIR).parent / args.manifest
    test_rows = load_jsonl(root / "test.jsonl")
    ds = ManifestSyntheticDataset(root / "test.jsonl", patches_per_row=1)
    loader = DataLoader(ds, batch_size=1, shuffle=False)

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    rows_out = []
    subgroup_out = []

    for name, factory in MODELS.items():
        model = factory().to(device)
        ckpt = Path(args.ckpt_dir) / f"{name}_v1.pt"
        if ckpt.is_file():
            model.load_state_dict(torch.load(ckpt, map_location=device))
            print("loaded", ckpt)
        else:
            print("WARNING: no checkpoint for", name, "- using random weights")
        model.eval()
        n_params = count_params(model)

        all_psnr = []
        all_ssim = []
        times = []
        buckets = {k: {"psnr": [], "ssim": []} for k in SUBGROUP_KEYS}

        with torch.no_grad():
            for i, (deg, clean) in enumerate(loader):
                deg, clean = deg.to(device), clean.to(device)
                t0 = time.perf_counter()
                out = model(deg)
                times.append((time.perf_counter() - t0) * 1000)
                p = psnr(out, clean)
                s = ssim_simple(out, clean)
                all_psnr.append(p)
                all_ssim.append(s)
                key = subgroup_of(test_rows[i])
                if key in buckets:
                    buckets[key]["psnr"].append(p)
                    buckets[key]["ssim"].append(s)

        held_psnr = buckets["held_out"]["psnr"]
        held_ssim = buckets["held_out"]["ssim"]
        row = {
            "model": name,
            "params": n_params,
            "psnr": round(sum(all_psnr) / len(all_psnr), 3),
            "ssim": round(sum(all_ssim) / len(all_ssim), 4),
            "ms_per_img": round(sum(times) / len(times), 1),
            "held_out_psnr": round(sum(held_psnr) / max(len(held_psnr), 1), 3) if held_psnr else "",
            "held_out_ssim": round(sum(held_ssim) / max(len(held_ssim), 1), 4) if held_ssim else "",
            "ckpt": str(ckpt) if ckpt.is_file() else "none",
        }
        rows_out.append(row)
        print(row)

        for key in SUBGROUP_KEYS:
            subgroup_out.append(
                {
                    "model": name,
                    "subgroup": key,
                    "n": len(buckets[key]["psnr"]),
                    "psnr": _mean(buckets[key]["psnr"]),
                    "ssim": _mean(buckets[key]["ssim"]),
                }
            )

    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_out[0].keys()))
        w.writeheader()
        w.writerows(rows_out)

    with open(args.out_subgroups, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["model", "subgroup", "n", "psnr", "ssim"])
        w.writeheader()
        w.writerows(subgroup_out)

    summary = {
        "manifest": args.manifest,
        "n_test": len(test_rows),
        "rows": rows_out,
        "subgroups": subgroup_out,
    }
    Path(args.out).with_suffix(".json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("wrote", args.out)
    print("wrote", args.out_subgroups)


if __name__ == "__main__":
    main()
