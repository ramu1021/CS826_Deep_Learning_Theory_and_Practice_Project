# Results — first CPU pass (main table)

**Source files:**  
- `tables/first_pass_comparison.csv` (overall)  
- `tables/first_pass_subgroups.csv` (by degradation type)  

**Setup:** v1.0 · 8 epochs · batch 2 · L1 · Adam 1e-3 · CPU · same frozen test

| Model | Params | PSNR ↑ | SSIM ↑ | ms/img | Held-out PSNR | Held-out SSIM |
|-------|--------|--------|--------|--------|---------------|---------------|
| Autoencoder | 258,723 | 16.23 | 0.463 | 3.1 | 22.57 | 0.441 |
| DnCNN | 188,803 | 21.84 | 0.837 | 29.3 | 20.26 | 0.011 |
| U-Net | 1,925,667 | 16.29 | 0.508 | 25.9 | 17.37 | 0.198 |
| **MPRNet-lite** | 22,022 | **23.01** | **0.887** | 4.5 | **24.87** | 0.589 |
| Restormer-lite | 60,467 | 22.55 | 0.884 | 10.2 | 24.26 | 0.505 |

Numbers from frozen `runs/comparison.csv` (PSNR/SSIM). ms/img is approximate CPU timing.

## Ranking (first pass, average test PSNR)

1. MPRNet-lite  
2. Restormer-lite  
3. DnCNN  
4. U-Net ≈ Autoencoder (both weak under 8 epochs)

## Subgroup PSNR (same frozen test)

Counts: noise_only=4, blur_only=3, low_light_only=3, seen_compound=4, held_out=1 (`te_015`).

| Model | Noise | Blur | Low-light | Seen compound | Held-out |
|-------|------:|-----:|----------:|--------------:|---------:|
| Autoencoder | 16.87 | 15.77 | 15.82 | 14.65 | 22.57 |
| DnCNN | 24.85 | 24.47 | 16.98 | 20.90 | 20.26 |
| U-Net | 17.18 | 15.66 | 17.30 | 14.84 | 17.37 |
| MPRNet-lite | 21.66 | **26.61** | **20.26** | **23.27** | **24.87** |
| Restormer-lite | **24.61** | 24.87 | 18.57 | 21.30 | 24.26 |

Full SSIM + `n` columns: `tables/first_pass_subgroups.csv`.

## Held-out dark+blur

MPRNet-lite and Restormer-lite look stronger than U-Net/Autoencoder on held-out PSNR.  
DnCNN held-out SSIM is oddly tiny — explained in follow-up notes (clamp / dark image).

## How to use in the report

Put the overall table in Results and the subgroup table in the **Comparison study**.  
Say clearly this is a **short CPU baseline**.  
If you also show Karishma’s longer U-Net numbers, keep them in a **separate** table so the fair first-pass compare stays clear.
