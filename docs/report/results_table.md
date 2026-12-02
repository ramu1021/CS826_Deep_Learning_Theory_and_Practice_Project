# Results (first CPU pass)

Same frozen test set. Manifest **v1.0**. Source file: `runs/comparison.csv` (copied here as `results_table.csv`).

| Model | Params | PSNR ↑ | SSIM ↑ | ms/img | Held-out PSNR (low_light+blur) |
|-------|--------|--------|--------|--------|--------------------------------|
| Autoencoder | 258,723 | 16.23 | 0.463 | 3.1 | 22.57 |
| DnCNN | 188,803 | 21.84 | 0.837 | 29.3 | 20.26 |
| U-Net | 1,925,667 | 16.29 | 0.508 | 25.9 | 17.37 |
| MPRNet-lite | 22,022 | 23.01 | 0.887 | 4.5 | 24.87 |
| Restormer-lite | 60,467 | 22.55 | 0.884 | 10.2 | 24.26 |

Higher PSNR / SSIM = closer to clean image (on this test).  
ms/img = rough speed on our CPU (lower is faster).

If someone retrains later, replace this table and re-run compare.