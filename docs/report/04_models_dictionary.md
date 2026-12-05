# Models dictionary

All models take degraded RGB → restored RGB, same size. Blind (no damage label).

| # | Name | Simple idea | Approx. params | Pair owners |
|---|------|-------------|----------------|-------------|
| 1 | Conv Autoencoder | Compress then expand | 258,723 | Pranesh, Jayasuriya |
| 2 | DnCNN-lite | Predict residual, add to input, clamp | 188,803 | Karishma, AGARAMUTHALVAN |
| 3 | U-Net | Encode / decode + **concat** skips | 1,925,667 | Jaswanth, Karishma |
| 4 | MPRNet-lite | Two residual stages | 22,022 | Jaswanth, Pranesh |
| 5 | Restormer-lite | Channel attention blocks (lite) | 60,467 | Pranesh, Ashwini |

## Extra detail (for method section)

### Autoencoder
Encoder shrinks spatial size; decoder grows back; sigmoid output.

### DnCNN-lite
Stack of conv (+ BatchNorm in middle). Output = clamp(input + residual).  
On very dark held-out inputs, clamp can crush the image → SSIM can look strangely low even if PSNR is OK (see follow-up notes).

### U-Net
3 encoder levels, bottleneck, 3 decoder levels. Skips = **concat** (not add).  
Biggest model here → needs more epochs on CPU to catch up.

### MPRNet-lite
Not full MPRNet paper. Two stages, each: conv blocks + residual add. Width 32.

### Restormer-lite
Not full Restormer paper. Few channel-attention blocks + residual. Small width for coursework.

## Naming note for the report

Always say **lite / simplified** so markers know we did not copy full official codebases.