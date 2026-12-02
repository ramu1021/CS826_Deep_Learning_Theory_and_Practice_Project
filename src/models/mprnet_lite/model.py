import torch
import torch.nn as nn


class Stage(nn.Module):
    def __init__(self, channels=3, width=32):
        super().__init__()
        self.body = nn.Sequential(
            nn.Conv2d(channels, width, 3, padding=1),
            nn.ReLU(inplace=True),
            nn.Conv2d(width, width, 3, padding=1),
            nn.ReLU(inplace=True),
            nn.Conv2d(width, channels, 3, padding=1),
        )

    def forward(self, x):
        return x + self.body(x)


class MPRNetLite(nn.Module):
    def __init__(self, channels=3, width=32, num_stages=2):
        super().__init__()
        self.stages = nn.ModuleList([Stage(channels, width) for _ in range(num_stages)])

    def forward(self, x):
        for stage in self.stages:
            x = stage(x)
        return torch.clamp(x, 0.0, 1.0)