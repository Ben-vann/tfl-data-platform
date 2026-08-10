import subprocess
import sys


steps = [
    "src/extract_line_status.py",
    "src/transform_line_status.py",
    "src/load_line_status.py"
]

for step in steps:
    print(f"\nRunning {step}...")

    result = subprocess.run(
        [sys.executable, step],
        check=True
    )

print("\nPipeline completed successfully.")
