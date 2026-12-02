import torch


def psnr(pred, target, eps=1e-8):
    mse = torch.mean((pred - target) ** 2).item()
    if mse < eps:
        return 99.0
    return float(10.0 * torch.log10(torch.tensor(1.0 / mse)))


def ssim_simple(pred, target, eps=1e-8):
    # small SSIM for coursework — not the full multi-scale paper version
    pred = pred.clamp(0, 1)
    target = target.clamp(0, 1)
    c1 = 0.01 ** 2
    c2 = 0.03 ** 2
    mu_x = pred.mean()
    mu_y = target.mean()
    sigma_x = ((pred - mu_x) ** 2).mean()
    sigma_y = ((target - mu_y) ** 2).mean()
    sigma_xy = ((pred - mu_x) * (target - mu_y)).mean()
    num = (2 * mu_x * mu_y + c1) * (2 * sigma_xy + c2)
    den = (mu_x**2 + mu_y**2 + c1) * (sigma_x + sigma_y + c2)
    return float((num / (den + eps)).item())


def count_params(model):
    return sum(p.numel() for p in model.parameters() if p.requires_grad)