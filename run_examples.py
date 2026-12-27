"""Run the standalone fictional examples with embedded assertions enabled."""
from pathlib import Path
import subprocess
import sys

if sys.flags.optimize:
    raise SystemExit("Run without -O: the examples use embedded assertions.")
root = Path(__file__).resolve().parent
scripts = sorted((root / "examples").glob("*.py"))
for script in scripts:
    print(f"Running {script.name}", flush=True)
    subprocess.run([sys.executable, str(script)], cwd=root, check=True)
print(f"PASS: {len(scripts)} fictional examples completed with assertions enabled.")
