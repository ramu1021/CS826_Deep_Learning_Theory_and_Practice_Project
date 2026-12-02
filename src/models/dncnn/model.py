import torch
import torch.nn as nn


class DnCNNLite(nn.Module):
    def __init__(self, channels=3, width=64, depth=7):
        super().__init__()
        layers = [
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