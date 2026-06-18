#!/usr/bin/env python3
"""Verify that all dependencies in requirements.txt can be imported without conflict."""

import sys
import importlib

# Map of pip package names to their Python import names
PACKAGES = {
    "Flask": "flask",
    "requests": "requests",
    "botocore": "botocore",
    "boto3": "boto3",
    "urllib3": "urllib3",
    "werkzeug": "werkzeug",
}

def main():
    failed = []
    passed = []
    for pip_name, import_name in PACKAGES.items():
        try:
            mod = importlib.import_module(import_name)
            version = getattr(mod, "__version__", "unknown")
            passed.append(f"  OK   {pip_name} ({import_name}) -> {version}")
        except ImportError as e:
            failed.append(f"  FAIL {pip_name} ({import_name}) -> {e}")

    for line in passed:
        print(line)
    for line in failed:
        print(line)

    # Verify urllib3 version is within botocore's accepted range
    import urllib3
    v = urllib3.__version__
    major, minor, patch = (int(x) for x in v.split(".")[:3])
    if major == 1 and minor <= 26:
        print(f"  OK   urllib3=={v} is compatible with botocore (requires <1.27)")
    else:
        print(f"  FAIL urllib3=={v} may NOT be compatible with botocore (requires <1.27)")
        failed.append("urllib3 version")

    print()
    if failed:
        print(f"RESULT: {len(failed)} package(s) FAILED verification.")
        sys.exit(1)
    else:
        print(f"RESULT: All {len(passed)} packages verified successfully.")
        sys.exit(0)

if __name__ == "__main__":
    main()
