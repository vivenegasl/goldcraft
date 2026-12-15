#!/usr/bin/env python3
"""Summarize Trivy JSON and fail when the scanned image has critical findings."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_trivy_report.py REPORT.json", file=sys.stderr)
        return 2

    report = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    counts = {"CRITICAL": 0, "HIGH": 0}
    names: list[str] = []
    for result in report.get("Results") or []:
        for vuln in result.get("Vulnerabilities") or []:
            severity = vuln.get("Severity", "UNKNOWN").upper()
            if severity in counts:
                counts[severity] += 1
                names.append(f"{severity}: {vuln.get('VulnerabilityID', 'unknown')} ({result.get('Target', 'target')})")

    print(f"Trivy ARM64 image scan: {counts['CRITICAL']} CRITICAL, {counts['HIGH']} HIGH")
    for name in names:
        print(name)
    if counts["HIGH"]:
        print("Review the uploaded report and record disposition before inviting staging testers.")
    if counts["CRITICAL"]:
        print("Critical findings block staging.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
