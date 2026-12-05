# Experiment log (facts)

| ID | What | Outcome |
|----|------|---------|
| g01 | Smoke all 5 models | PASS |
| g02 | Train autoencoder 8 ep | ckpt saved; in first-pass table |
| g03 | Train dncnn 8 ep | ckpt saved; in first-pass table |
| g04 | Train unet 8 ep | ckpt saved; weaker scores |
| g05 | Train mprnet 8 ep | best first-pass PSNR/SSIM |
| g06 | Train restormer 8 ep | 2nd best first-pass |
| g07 | Compare on frozen test | `tables/first_pass_comparison.csv` |
| k01 | Karishma U-Net 25 ep | test PSNR ~19.5; best val ep 22 |
| k02 | Karishma DnCNN 15 ep | test PSNR ~20.7; held-out SSIM still odd |
| k03 | Figures | loss curves + qualitative grid in `figures/` |

Device for main pass: CPU, 16 threads available on the laptop used for the first run.