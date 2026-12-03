# U-Net & DnCNN Follow-Up Runs (Karishma RAMESH)

- **Manifest:** `v1.0` (`70` train / `15` val / `15` test, DIV2K valid HR, `128x128` patches, `batch_size=2`, `L1Loss`, `Adam lr=1e-3`, seed `82610`, CPU).
- **First-pass baseline:** [`comparison.csv`](comparison.csv) left untouched.
- **Loss curves CSV:** [`karishma_loss_curves.csv`](karishma_loss_curves.csv)

## Summary vs. First 8-Epoch Pass

| Model | Run | Best Val Epoch | Test PSNR (dB) | Test SSIM | Held-Out (`te_015`) PSNR | Held-Out SSIM |
|---|---|---:|---:|---:|---:|---:|
| `UNetLite` | 8 ep (`comparison.csv`) | — | 16.288 | 0.5082 | 17.368 | 0.1984 |
| `UNetLite` | 25 ep | 22 (`valL1=0.0991`) | 19.508 | 0.8109 | 24.680 | 0.6055 |
| `DnCNNLite` | 8 ep (local repro) | 8 (`valL1=0.0821`) | 20.471 | 0.8239 | 19.330 | 0.2361 |
| `DnCNNLite` | 15 ep | 15 (`valL1=0.0833`) | 20.725 | 0.8408 | 20.213 | 0.0568 |

## DnCNN Held-Out (`te_015`, DIV2K `0900`, `low_light+blur`) Observation

- Clean patch `0900` is dark (`mean=0.0589`, `std=0.0787`); after `low_light (gamma=1.8) + blur`, input `mean=0.0134`.
- `DnCNNLite` uses `torch.clamp(x + self.body(x), 0.0, 1.0)`. On unseen `low_light+blur`, the residual pushes pixel values below zero and `clamp` clips most of the image to `0.0` (`out_mean=0.0068`, `out_std=0.0415`, `cov_xy=0.000552`), causing `ssim_simple` to drop near zero while MSE/PSNR stays ~20.2 dB.

## Plots & Fixed Qualitative Examples (`te_001`, `te_004`, `te_015`)

![Train vs Validation L1 Loss Curves](../docs/figures/karishma_loss_curves.png)

![Qualitative Comparison on te_001, te_004, te_015](../docs/figures/karishma_unet_dncnn_qual.png)
