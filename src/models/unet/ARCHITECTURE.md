# UNetLite Architecture (Issue #12)

Reference diagram and tensor shapes for [`model.py`](model.py) (`UNetLite(in_channels=3, out_channels=3, base=32)`, **1,925,667** parameters, `PATCH_SIZE = 128`).

- **Skip connections:** `torch.cat([upsampled, encoder_feat], dim=1)` (**concat**, not add).
- **ConvBlock:** `Conv2d(3x3, pad=1) -> ReLU -> Conv2d(3x3, pad=1) -> ReLU`.

```mermaid
flowchart LR
    IN["Input RGB Patch (B, 3, 128, 128)"] --> E1["enc1: ConvBlock(3 -> 32) -> e1 (B, 32, 128, 128)"]
    E1 --> P1["MaxPool2d(2) -> (B, 32, 64, 64)"]
    P1 --> E2["enc2: ConvBlock(32 -> 64) -> e2 (B, 64, 64, 64)"]
    E2 --> P2["MaxPool2d(2) -> (B, 64, 32, 32)"]
    P2 --> E3["enc3: ConvBlock(64 -> 128) -> e3 (B, 128, 32, 32)"]
    E3 --> P3["MaxPool2d(2) -> (B, 128, 16, 16)"]
    P3 --> BN["bottleneck: ConvBlock(128 -> 256) -> b (B, 256, 16, 16)"]

    BN --> U3["up3: ConvTranspose2d(256 -> 128, k=2, s=2)"]
    U3 --> C3["concat dim=1 with e3 -> (B, 256, 32, 32)"]
    E3 -. "skip concat (e3)" .-> C3
    C3 --> D3["dec3: ConvBlock(256 -> 128) -> d3 (B, 128, 32, 32)"]

    D3 --> U2["up2: ConvTranspose2d(128 -> 64, k=2, s=2)"]
    U2 --> C2["concat dim=1 with e2 -> (B, 128, 64, 64)"]
    E2 -. "skip concat (e2)" .-> C2
    C2 --> D2["dec2: ConvBlock(128 -> 64) -> d2 (B, 64, 64, 64)"]

    D2 --> U1["up1: ConvTranspose2d(64 -> 32, k=2, s=2)"]
    U1 --> C1["concat dim=1 with e1 -> (B, 64, 128, 128)"]
    E1 -. "skip concat (e1)" .-> C1
    C1 --> D1["dec1: ConvBlock(64 -> 32) -> d1 (B, 32, 128, 128)"]

    D1 --> OUT["out: Conv2d(32 -> 3, k=1) + Sigmoid -> (B, 3, 128, 128)"]
```

| Stage | Module | Output Shape | Skip |
|---|---|---|---|
| Encoder 1 | `enc1` | `(B, 32, 128, 128)` | Saved `e1` |
| Encoder 2 | `pool` + `enc2` | `(B, 64, 64, 64)` | Saved `e2` |
| Encoder 3 | `pool` + `enc3` | `(B, 128, 32, 32)` | Saved `e3` |
| Bottleneck | `pool` + `bottleneck` | `(B, 256, 16, 16)` | — |
| Decoder 3 | `up3` + `cat(..., e3)` + `dec3` | `(B, 128, 32, 32)` | Concat (`128+128`) |
| Decoder 2 | `up2` + `cat(..., e2)` + `dec2` | `(B, 64, 64, 64)` | Concat (`64+64`) |
| Decoder 1 | `up1` + `cat(..., e1)` + `dec1` | `(B, 32, 128, 128)` | Concat (`32+32`) |
| Output | `Conv2d(32, 3, 1)` + `sigmoid` | `(B, 3, 128, 128)` | — |
