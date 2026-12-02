"""Synthetic degradations on tensors in [0, 1], shape (C, H, W)."""

from __future__ import annotations

import torch
import torch.nn.functional as F


def add_gaussian_noise(x: torch.Tensor, sigma: float = 0.05, generator: torch.Generator | None = None) -> torch.Tensor:
    noise = torch.randn(x.shape, generator=generator, device=x.device, dtype=x.dtype) * sigma
    return (x + noise).clamp(0.0, 1.0)


def gaussian_blur(x: torch.Tensor, kernel_size: int = 5, sigma: float = 1.2) -> torch.Tensor:
    k = kernel_size if kernel_size % 2 == 1 else kernel_size + 1
    coords = torch.arange(k, dtype=x.dtype, device=x.device) - k // 2
    g1 = torch.exp(-(coords**2) / (2 * sigma**2))
    g1 = g1 / g1.sum()
    g2 = (g1[:, None] * g1[None, :]).view(1, 1, k, k)
    g2 = g2.expand(x.shape[0], 1, k, k)
    return F.conv2d(x.unsqueeze(0), g2, padding=k // 2, groups=x.shape[0]).squeeze(0).clamp(0.0, 1.0)


def low_light(x: torch.Tensor, gamma: float = 1.8) -> torch.Tensor:
    return (x ** gamma).clamp(0.0, 1.0)


def apply_degradations(
    clean: torch.Tensor,
    names: list[str],
    generator: torch.Generator | None = None,
) -> torch.Tensor:
    y = clean.clone()
    for name in names:
        if name == "noise":
            y = add_gaussian_noise(y, generator=generator)
        elif name == "blur":
            y = gaussian_blur(y)
        elif name == "low_light":
            y = low_light(y)
        else:
            raise ValueError(f"Unknown degradation: {name}")
    return y