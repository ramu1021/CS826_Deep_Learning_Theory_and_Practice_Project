# python -m src.train.smoke unet
# python -m src.train.smoke gate   (all models + leakage check)

import argparse

import torch
import torch.nn as nn

from src.data.audit_leakage import main as audit_main
from src.data.dataset import smoke_dataloader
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


def run_one(name, model, steps=5):
    loader = smoke_dataloader("train", batch_size=2)
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    loss_fn = nn.L1Loss()
    degraded, clean = next(iter(loader))
    out = model(degraded)
    assert out.shape == clean.shape
    loss = loss_fn(out, clean)
    loss.backward()
    print(f"[{name}] forward/backward ok, loss={loss.item():.4f}")
    for _ in range(steps):
        opt.zero_grad()
        degraded, clean = next(iter(loader))
        loss = loss_fn(model(degraded), clean)
        loss.backward()
        opt.step()
    print(f"[{name}] {steps} steps ok")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("target", choices=list(MODELS) + ["audit", "gate", "all"])
    args = p.parse_args()
    if args.target == "audit":
        audit_main()
        return
    if args.target == "gate" or args.target == "all":
        for k, factory in MODELS.items():
            run_one(k, factory())
        audit_main()
        return
    run_one(args.target, MODELS[args.target]())


if __name__ == "__main__":
    main()