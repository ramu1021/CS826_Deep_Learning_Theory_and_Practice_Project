# Observations (discussion points)

Edit wording as a group. Do not invent numbers.

## What went well

1. All five models run on the same data / same test.  
2. Leakage check passed (held-out combo only in test).  
3. First-pass table gives a clear fair ranking under equal budget.  
4. MPRNet-lite strong despite being small.  
5. Follow-up showed U-Net improves with more epochs.  
6. We have qualitative figures + loss curves for the report.

## What looked weak / odd

1. U-Net weak at 8 epochs (big model, short train).  
2. Autoencoder is a weak baseline (expected).  
3. DnCNN held-out SSIM near zero on dark+blur (clamp issue).  
4. Only 100 DIV2K images — not full train set.  
5. Restormer-lite did not dominate — small data + short CPU train likely hurt it.

## Discussion angles (useful sentences)

- Fair compare under equal epochs can favour smaller models.  
- Blind all-in-one is harder than single-task denoise/deblur.  
- Held-out compound tests generalisation.  
- Small data is a bigger problem for attention / larger nets.

## Figures available

- First-pass AE / MPRNet / Restormer curves: `figures/loss_curves_all5.png`  
- U-Net/DnCNN longer follow-up: `figures/loss_curves_unet_dncnn.png`  
- Qual all five (frozen ckpts): `figures/qual_all5.png`  
- Qual U-Net/DnCNN follow-up: `figures/qual_unet_dncnn.png`  
- Subgroup numbers: `tables/first_pass_subgroups.csv`

## Still optional before submit

- [ ] Colab GPU longer train if time  
- [ ] Extra qualitative IDs beyond te_001 / te_004 / te_015