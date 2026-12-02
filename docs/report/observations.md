# Observations (draft — edit together)

Write these into the report in your own words. Do not copy-paste as-is if the lecturer wants fully original prose.

## What went well

1. All five models run (smoke + short train) on the same data setup.  
2. Leakage check passed: low_light+blur not in train/val.  
3. Fair compare: same test list for everyone.  
4. On this short run, **MPRNet-lite** had the best average PSNR/SSIM and also did well on the held-out dark+blur sample.  
5. **Restormer-lite** was close behind and still small.

## What looked odd / weak

1. **U-Net** has many more parameters but lower scores here. Likely reason: only 8 epochs on CPU — bigger net needs more training.  
2. **Autoencoder** is a weak baseline (expected).  
3. **DnCNN** held-out SSIM looked weirdly low (0.01) on that one hard sample — worth checking a qualitative image; may be a bad case for residual learning under dark+blur.  
4. We only used **100** DIV2K valid images. Results will change if we add the full train set later.

## Simple takeaway for discussion

For a small, blind, multi-degradation setup on limited data, a small multi-stage model (MPRNet-lite) beat a large U-Net under the same short training budget. That is useful for the report: fair setup matters more than copying a big architecture.

## Still to add before final freeze

- [ ] A few before/after pictures for the report  
- [ ] Train/val loss curves (screenshot from training logs)  
- [ ] Optional longer training or Colab GPU  
- [ ] QA pair comments on GitHub