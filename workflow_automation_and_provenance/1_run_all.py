# Run each script in order
import subprocess
import sys

scripts = [
    "data_acquisition_and_integrity/DataAcquisition.py",
    "data_acquisition_and_integrity/DataIntegrityHashSHA256.py",
    "data_acquisition_and_integrity/DataIntegrityChecksum.py",
    "data_quality_and_cleaning/history_cta_cleaning.py",
]

for script in scripts:
    print(f"Running {script}...")
    subprocess.run([sys.executable, script], check=True)
