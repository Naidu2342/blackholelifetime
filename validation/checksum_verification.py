#!/usr/bin/env python3
"""
SHA-256 Checksum Verification Script for BlackHoleLife.

Purpose:
    Verify integrity of the frozen baseline notebook, root SHA256SUMS.txt
    manifest, and reproducibility_package/SHA256SUMS.csv manifest.

Inputs (repository-relative):
    - SHA256SUMS.txt
    - reproducibility_package/SHA256SUMS.csv

Outputs:
    - Stdout PASS / FAIL / NOT TESTED summary

Dependencies:
    Python >= 3.10 standard library (csv, hashlib, pathlib)

Usage:
    python validation/checksum_verification.py
"""

from __future__ import annotations

import csv
import hashlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_root_manifest() -> tuple[str, int, list[str]]:
    manifest = ROOT / "SHA256SUMS.txt"
    if not manifest.exists():
        return "NOT TESTED", 0, ["SHA256SUMS.txt not found"]
    mismatches: list[str] = []
    count = 0
    for line in manifest.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        digest, rel = line.split(None, 1)
        target = ROOT / rel.strip()
        count += 1
        if not target.exists():
            mismatches.append(f"MISSING: {rel}")
        elif sha256_file(target) != digest:
            mismatches.append(f"MISMATCH: {rel}")
    return ("PASS" if not mismatches else "FAIL"), count, mismatches


def verify_package_manifest() -> tuple[str, int, list[str]]:
    manifest = ROOT / "reproducibility_package" / "SHA256SUMS.csv"
    if not manifest.exists():
        return "NOT TESTED", 0, ["reproducibility_package/SHA256SUMS.csv not found"]
    mismatches: list[str] = []
    count = 0
    with manifest.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            count += 1
            rel = row["relative_path"]
            target = ROOT / "reproducibility_package" / rel
            if not target.exists():
                mismatches.append(f"MISSING: reproducibility_package/{rel}")
            elif sha256_file(target) != row["sha256"]:
                mismatches.append(f"MISMATCH: reproducibility_package/{rel}")
    return ("PASS" if not mismatches else "FAIL"), count, mismatches


def main() -> int:
    s1, n1, e1 = verify_root_manifest()
    print(f"[{s1}] Root SHA256SUMS.txt ({n1} files checked)")
    for err in e1:
        print(f"  - {err}")

    s2, n2, e2 = verify_package_manifest()
    print(f"[{s2}] reproducibility_package/SHA256SUMS.csv ({n2} files checked)")
    for err in e2:
        print(f"  - {err}")

    if "FAIL" in (s1, s2):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
