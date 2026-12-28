"""Run the accompanying computations and compare stdout with the recorded output."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
for folder in ("verification", "audit"):
    for task in sorted((root / folder).glob("*.py")):
        print(task.name, flush=True)
        run = subprocess.run([sys.executable, "-B", task.name], cwd=task.parent, check=True, capture_output=True, text=True)
        expected = task.parent / "expected" / (task.stem + ".txt")
        if run.stdout != expected.read_text(encoding="utf-8"):
            sys.exit(f"Output differs for {task.name}. Run it directly to inspect the difference.")
print("All 21 outputs matched.")
