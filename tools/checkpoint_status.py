#!/usr/bin/env python3
"""Show resumable LoRA Trainer checkpoints.

Usage:
    python tools/checkpoint_status.py adapters/n21-lora/_ckpt

The command is read-only. Resume training with:
    python steps/2_train.py --resume
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def step_number(path: Path) -> int:
    try:
        return int(path.name.rsplit("-", 1)[1])
    except (IndexError, ValueError):
        return -1


parser = argparse.ArgumentParser()
parser.add_argument("path", nargs="?", default="adapters/n21-lora/_ckpt")
args = parser.parse_args()
root = Path(args.path)
checkpoints = sorted((p for p in root.glob("checkpoint-*") if p.is_dir()), key=step_number)
if not checkpoints:
    print(f"No checkpoints found under {root}")
    raise SystemExit(0)

for checkpoint in checkpoints:
    state_path = checkpoint / "trainer_state.json"
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    print(f"{checkpoint}: step={state.get('global_step', step_number(checkpoint))}"
          f" best={state.get('best_model_checkpoint') or '-'}")
print(f"Newest checkpoint: {checkpoints[-1]}")
print("Resume command: python steps/2_train.py --resume")
