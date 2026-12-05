# Follow-up — longer U-Net & DnCNN (Karishma)

Same data settings as first pass (v1.0, CPU, L1, Adam 1e-3, batch 2).  
First-pass CSV was **not** overwritten.

## Summary vs first 8-epoch pass

| Model | Run | Best val epoch | Test PSNR | Test SSIM | Held-out PSNR (`te_015`) | Held-out SSIM |
|-------|-----|----------------|-----------|-----------|--------------------------|---------------|
| U-Net | 8 ep (first pass) | — | 16.29 | 0.508 | 17.37 | 0.198 |
| U-Net | **25 ep** | 22 | **19.51** | **0.811** | **24.68** | 0.606 |
| DnCNN | 8 ep (local re-run) | 8 | 20.47 | 0.824 | 19.33 | 0.236 |
| DnCNN | **15 ep** | 15 | 20.73 | 0.841 | 20.21 | 0.057 |

Loss-per-epoch numbers: `tables/followup_loss_curves.csv`

## Figures (already in this folder)

1. `figures/loss_curves_unet_dncnn.png` — train vs val L1  
2. `figures/qual_unet_dncnn.png` — degraded / U-Net / DnCNN / clean for:
   - `te_001` noise  
   - `te_004` noise+blur  
   - `te_015` low_light+blur (held-out)

## DnCNN held-out SSIM note (for discussion)

On `te_015` (very dark after low_light+blur), DnCNN residual + clamp can push many pixels to 0.  
PSNR can stay ~20 while simple SSIM collapses. Useful “failure case” for the report.

## Takeaway

U-Net was not “bad architecture” — it was **under-trained** at 8 epochs. Longer training helped a lot.