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
| k03 | Figures | U-Net/DnCNN follow-up loss + qual |
| g08 | Subgroup compare (#23) | `tables/first_pass_subgroups.csv` |
| g09 | Curve log (AE/MPRNet/Restormer 8 ep; no ckpt overwrite) | `runs/first_pass_loss_curves.csv` + `figures/loss_curves_all5.png` |
| g10 | Qual all 5 models | `figures/qual_all5.png` |

Note: U-Net/DnCNN first-pass curve retrain skipped (too slow on CPU); use follow-up curves in `figures/loss_curves_unet_dncnn.png` for those two.

Device for main pass: CPU, 16 threads available on the laptop used for the first run.