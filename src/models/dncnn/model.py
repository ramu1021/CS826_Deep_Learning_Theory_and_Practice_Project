"""DnCNN-style residual CNN — predicts residual added to input."""

from __future__ import annotations

import torch
import torch.nn as nn


class DnCNNLite(nn.Module):
    def __init__(self, channels: int = 3, width: int = 64, depth: int = 7):
        super().__init__()
        layers: list[nn.Module] = [
            nn.Conv2d(channels, width, 3, padding=1),
            nn.ReLU(inplace=True),
        ]
        for _ in range(depth - 2):
            layers += [
                nn.Conv2d(width, width, 3, padding=1),
                nn.BatchNorm2d(width),
                nn.ReLU(inplace=True),
            ]
        layers.append(nn.Conv2d(width, channels, 3, padding=1))
        self.body = nn.Sequential(*layers)

    def forward(self, x):
        return torch.clamp(x + self.body(x), 0.0, 1.0)