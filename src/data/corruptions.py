import torch
import torch.nn.functional as F


def add_gaussian_noise(x, sigma=0.05, generator=None):
    noise = torch.randn(x.shape, generator=generator, device=x.device, dtype=x.dtype) * sigma
    return (x + noise).clamp(0.0, 1.0)


def gaussian_blur(x, kernel_size=5, sigma=1.2):
    k = kernel_size if kernel_size % 2 == 1 else kernel_size + 1
    coords = torch.arange(k, dtype=x.dtype, device=x.device) - k // 2
    g1 = torch.exp(-(coords**2) / (2 * sigma**2))
    g1 = g1 / g1.sum()
    g2 = (g1[:, None] * g1[None, :]).view(1, 1, k, k)
    g2 = g2.expand(x.shape[0], 1, k, k)
    return F.conv2d(x.unsqueeze(0), g2, padding=k // 2, groups=x.shape[0]).squeeze(0).clamp(0.0, 1.0)


def low_light(x, gamma=1.8):
    return (x ** gamma).clamp(0.0, 1.0)


def apply_degradations(clean, names, generator=None):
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