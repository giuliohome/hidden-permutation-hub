"""Run every check script and report which ones pass.

Usage: python run_all.py from the folder that contains the scripts (scripts/ in the repository,
anc/ in the Hexagon source package)."""
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
scripts = sorted(here.glob("0*.py"))
failed = []
for script in scripts:
    print(f"=== {script.name} ===", flush=True)
    if subprocess.run([sys.executable, str(script)], cwd=str(here)).returncode != 0:
        failed.append(script.name)
    print(flush=True)
if failed:
    print("FAILED: " + ", ".join(failed))
    sys.exit(1)
print(f"All {len(scripts)} check scripts passed.")
