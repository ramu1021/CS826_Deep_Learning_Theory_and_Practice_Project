"""PSNR for tensors in [0, 1]."""

from __future__ import annotations

import torch


def psnr(pred: torch.Tensor, target: torch.Tensor, eps: float = 1e-8) -> float:
    mse = torch.mean((pred - target) ** 2).item()
    if mse < eps:
        return 99.0
    return float(10.0 * torch.log10(torch.tensor(1.0 / mse)).item())