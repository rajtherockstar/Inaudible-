#!/usr/bin/env python3
"""
Auto-detect and install missing dependencies for Inaudible.
Run from project root: python install_dependencies.py
"""

import subprocess
import sys


REQUIRED = [
    "flask",
    "numpy",
    "sounddevice",
]


def check_import(module_name: str) -> bool:
    try:
        __import__(module_name)
        return True
    except ImportError:
        return False


def pip_install(package: str) -> bool:
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", package],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            if result.stderr:
                print(f"    pip stderr: {result.stderr.strip()}")
            return False
        return True
    except Exception as e:
        print(f"    Error: {e}")
        return False


def main():
    print("Inaudible — Checking dependencies...")
    missing = []
    for pkg in REQUIRED:
        # sounddevice -> import sounddevice; flask -> import flask; numpy -> import numpy
        mod = "flask" if pkg == "flask" else pkg
        if check_import(mod):
            print(f"  OK: {pkg}")
        else:
            print(f"  MISSING: {pkg}")
            missing.append(pkg)

    if not missing:
        print("All dependencies are installed.")
        return 0

    print("\nInstalling missing packages...")
    for pkg in missing:
        print(f"  Installing {pkg}...")
        if pip_install(pkg):
            print(f"  Installed: {pkg}")
        else:
            print(f"  FAILED to install {pkg}. Try: pip install {pkg}")
            return 1

    print("\nDone. You can run: python app.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
