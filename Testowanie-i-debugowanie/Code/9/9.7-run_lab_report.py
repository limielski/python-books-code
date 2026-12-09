import argparse
import json
import subprocess
import sys
from pathlib import Path


def run_stage(label, arguments, timeout):
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "pytest", *arguments],
            capture_output=True, timeout=timeout,
        )
    except subprocess.TimeoutExpired as error:
        return {
            "stage": label, "status": "timeout", "returncode": None,
            "stdout": (error.stdout or b"").decode("utf-8", errors="replace"),
            "stderr": (error.stderr or b"").decode("utf-8", errors="replace"),
        }
    return {
        "stage": label, "status": "ok" if proc.returncode == 0 else "failed",
        "returncode": proc.returncode,
        "stdout": proc.stdout.decode("utf-8", errors="replace"),
        "stderr": proc.stderr.decode("utf-8", errors="replace"),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("report", type=Path)
    parser.add_argument("--timeout", type=float, default=30)
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("--timeout musi być dodatni")
    stages = [
        ("model", ["-q", "test_lab_project.py::test_sample_application_changes_level_once"]),
        ("konsola-i-logi", ["-q", "test_lab_project.py",
                           "-k", "not test_sample_application_changes_level_once"]),
    ]
    with args.report.open("x", encoding="utf-8") as file:
        results = [run_stage(label, command, args.timeout) for label, command in stages]
        json.dump({"python": sys.version.split()[0], "stages": results},
                  file, ensure_ascii=False, indent=2)
        file.write("\n")
    for result in results:
        print(result["stage"], result["status"], result["returncode"])
    return 0 if all(item["status"] == "ok" for item in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
