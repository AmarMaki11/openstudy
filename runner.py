import json
import subprocess
import sys
from pathlib import Path

def load_exercise(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data.get("cases"), list):
        raise ValueError("Exercise must contain a cases list")
    for index, case in enumerate(data["cases"]):
        if not isinstance(case, dict) or not isinstance(case.get("input"), str) or not isinstance(case.get("expected"), str):
            raise ValueError(f"Case {index} must contain string input and expected fields")
    return data

def run_submission(source_path, exercise, timeout=2):
    """Run trusted local Python source against examples; not a security sandbox."""
    source_path = Path(source_path)
    if not source_path.is_file():
        raise FileNotFoundError(source_path)
    results = []
    for case in exercise["cases"]:
        try:
            completed = subprocess.run(
                [sys.executable, str(source_path.resolve())],
                input=case["input"], text=True, capture_output=True,
                timeout=timeout, check=False
            )
            results.append({
                "passed": completed.returncode == 0 and completed.stdout == case["expected"],
                "stdout": completed.stdout, "stderr": completed.stderr,
                "returncode": completed.returncode
            })
        except subprocess.TimeoutExpired:
            results.append({"passed": False, "stdout": "", "stderr": "Timed out", "returncode": None})
    return results
