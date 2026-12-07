import subprocess
import sys

from pipeline_logger import log_info, log_error

scripts = [
    "python_scripts/extract_data.py",
    "python_scripts/check_data_quality.py",
    "python_scripts/clean_data.py",
    "python_scripts/verify_cleaned_data.py",
    "python_scripts/load_data_to_mysql.py"
]

print("\nAUTOMATED BI PIPELINE")
print("=====================")

log_info("Pipeline started")

for script in scripts:
    print(f"\nRunning: {script}")
    log_info(f"Started: {script}")

    result = subprocess.run(
        [sys.executable, script]
    )

    if result.returncode != 0:
        error_message = f"Pipeline failed at: {script}"

        print(f"\n{error_message}")
        log_error(error_message)

        sys.exit(1)

    log_info(f"Completed successfully: {script}")

print("\n=====================")
print("PIPELINE COMPLETED SUCCESSFULLY!")

log_info("Pipeline completed successfully")