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

## Still nice to add before submit (optional)

- [ ] Train/val curves for MPRNet / Restormer / Autoencoder too  
- [ ] More qualitative examples for all five  
- [ ] Colab GPU longer train if time