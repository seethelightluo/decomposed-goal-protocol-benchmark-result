#!/usr/bin/env python3
"""Verify that all dependencies from requirements.txt can be imported successfully."""

import importlib
import sys
import pkg_resources


def verify_imports():
    """Parse requirements.txt and verify each package can be imported."""
    failed = []
    passed = []

    with open("requirements.txt") as f:
        for line in f:
            line = line.strip()
            # Skip comments and empty lines
            if not line or line.startswith("#"):
                continue

            # Extract package name (before == or other version specifiers)
            if "==" in line:
                pkg_name = line.split("==")[0].strip()
            else:
                pkg_name = line.strip()

            # Map pip package names to import names
            import_map = {
                "Flask": "flask",
                "requests": "requests",
                "botocore": "botocore",
                "boto3": "boto3",
                "urllib3": "urllib3",
                "werkzeug": "werkzeug",
            }
            import_name = import_map.get(pkg_name, pkg_name)

            try:
                mod = importlib.import_module(import_name)
                version = getattr(mod, "__version__", "unknown")
                passed.append(f"  OK  {pkg_name} (imported as '{import_name}', version={version})")
            except ImportError as e:
                failed.append(f"  FAIL {pkg_name}: {e}")

    print("=== Dependency Import Verification ===\n")

    for msg in passed:
        print(msg)
    for msg in failed:
        print(msg)

    print(f"\n{'='*40}")
    print(f"Total: {len(passed) + len(failed)} | Passed: {len(passed)} | Failed: {len(failed)}")

    if failed:
        print("\nResult: FAILED - Some dependencies could not be imported.")
        sys.exit(1)
    else:
        print("\nResult: ALL PASSED - All dependencies imported successfully.")
        sys.exit(0)


if __name__ == "__main__":
    verify_imports()
