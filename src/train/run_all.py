# train all 5 then compare  (use project venv)
# .\.venv\Scripts\python -m src.train.run_all

import subprocess
import sys

MODELS = ["autoencoder", "dncnn", "unet", "mprnet", "restormer"]


def run(cmd):
    print(">>", " ".join(cmd), flush=True)
    r = subprocess.run(cmd)
    if r.returncode != 0:
        raise SystemExit(r.returncode)


def main():
    py = sys.executable
    run([py, "-m", "src.data.make_v1_manifest"])
    run([py, "-m", "src.data.audit_leakage"])
    run([py, "-m", "src.train.smoke", "gate"])
    for name in MODELS:
        run(
            [
                py,
                "-m",
                "src.train.train_lite",
                name,
                "--manifest",
                "v1.0",
                "--epochs",
                "8",
                "--batch-size",
                "2",
                "--save",
                f"checkpoints/{name}_v1.pt",
            ]
        )
    run([py, "-m", "src.eval.compare", "--manifest", "v1.0"])


if __name__ == "__main__":
    main()