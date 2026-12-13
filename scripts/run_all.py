"""Run the full local pipeline in order.

This will only process inputs that are present in data/raw/ and data/processed/.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"

STEPS = [
    "prepare_nredss.py",
    "prepare_ghs.py",
    "prepare_enterprise.py",
    "prepare_nerc.py",
    "prepare_minigrids.py",
    "analyze_reliability.py",
    "analyze_costs.py",
    "compare_africa.py",
    "make_figures.py",
    "build_report_snapshot.py",
    "build_dashboard.py",
]


def main() -> int:
    for step in STEPS:
        print(f"\n=== {step} ===")
        result = subprocess.run([sys.executable, str(SCRIPTS / step)], cwd=ROOT)
        if result.returncode != 0:
            print(f"[error] {step} failed with exit code {result.returncode}")
            return result.returncode
    print("\nPipeline complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
