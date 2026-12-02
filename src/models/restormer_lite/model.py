"""Lite restorer with channel attention (Restormer-inspired, not full paper)."""

from __future__ import annotations

import torch
import torch.nn as nn


class ChannelAttentionBlock(nn.Module):
    def __init__(self, channels: int, hidden: int = 16):
        super().__init__()
        self.attn = nn.Sequential(
            nn.AdaptiveAvgPool2d(1),
            nn.Conv2d(channels, hidden, 1),
            nn.ReLU(inplace=True),
            nn.Conv2d(hidden, channels, 1),
            nn.Sigmoid(),
        )
        self.conv = nn.Sequential(
            nn.Conv2d(channels, channels, 3, padding=1),
            nn.GELU(),
            nn.Conv2d(channels, channels, 3, padding=1),
        )

    def forward(self, x):
        return x + self.conv(x) * self.attn(x)


class RestormerLite(nn.Module):
    def __init__(self, channels: int = 3, width: int = 32, blocks: int = 3):
        super().__init__()
        self.in_proj = nn.Conv2d(channels, width, 3, padding=1)
        self.blocks = nn.Sequential(*[ChannelAttentionBlock(width) for _ in range(blocks)])
        self.out_proj = nn.Conv2d(width, channels, 3, padding=1)

    def forward(self, x):
        h = self.in_proj(x)
        h = self.blocks(h)
        return torch.clamp(x + self.out_proj(h), 0.0, 1.0)