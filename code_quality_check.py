#!/usr/bin/env python
"""
Code Quality Check and Auto-Fix Script
- Formats code with Black
- Sorts imports with isort
- Checks code quality with flake8
"""

import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Directories to check
APPS = [
    "users",
    "profiles",
    "game_history",
    "face_auth",
    "api",
    "motion_fighter_backend",
]


def run_command(cmd, description):
    """Run a command and print results"""
    print(f"\n{'='*60}")
    print(f"🔍 {description}")
    print(f"{'='*60}")

    try:
        result = subprocess.run(
            cmd, cwd=BASE_DIR, capture_output=True, text=True, check=False
        )

        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr)

        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running {description}: {e}")
        return False


def main():
    print("🚀 Starting Code Quality Check...")

    # 1. Format code with Black
    success_black = run_command(
        [
            sys.executable,
            "-m",
            "black",
            ".",
            "--exclude",
            "/(\.venv|migrations|__pycache__|\.git)/",
        ],
        "Formatting code with Black",
    )

    # 2. Sort imports with isort
    success_isort = run_command(
        [
            sys.executable,
            "-m",
            "isort",
            ".",
            "--skip-glob",
            "*/migrations/*",
            "--skip-glob",
            ".venv/*",
        ],
        "Sorting imports with isort",
    )

    # 3. Check code quality with flake8
    success_flake8 = run_command(
        [
            sys.executable,
            "-m",
            "flake8",
            ".",
            "--exclude=.venv,migrations,__pycache__",
            "--max-line-length=120",
            "--ignore=E203,W503",
        ],
        "Checking code quality with flake8",
    )

    # Summary
    print(f"\n{'='*60}")
    print("📊 CODE QUALITY SUMMARY")
    print(f"{'='*60}")
    print(
        f"✅ Black (Code Formatting):   {'PASSED' if success_black else 'NEEDS ATTENTION'}"
    )
    print(
        f"✅ isort (Import Sorting):    {'PASSED' if success_isort else 'NEEDS ATTENTION'}"
    )
    print(
        f"✅ flake8 (Code Quality):     {'PASSED' if success_flake8 else 'NEEDS ATTENTION'}"
    )

    print(f"\n{'='*60}")
    if success_black and success_isort and success_flake8:
        print("🎉 ALL CHECKS PASSED!")
    else:
        print("⚠️  Some checks need attention (see above)")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
