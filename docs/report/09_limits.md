# Limits (be honest)

1. **Small dataset** — 100 DIV2K valid images only; full train zip not used.  
2. **Why small?** Home download too slow + CPU time.  
3. **Not ideal for transformers** — Restormer-style models usually need more data and longer GPU training; our Restormer-lite result is under that limit.  
4. **CPU only** for main pass — 8 epochs is short.  
5. **Lite models** — inspired by papers, not full official implementations.  
6. **Simple SSIM** — not a full multi-scale library.  
7. **One held-out compound sample** in the first test list — subgroup score is noisy.  
## Suggested wording for the report

> Due to download and compute limits we used a 100-image DIV2K subset and short CPU training. This setting may favour compact CNN stages over larger U-Net / transformer-style models. Results support a fair coursework comparison, not claims of state-of-the-art performance.