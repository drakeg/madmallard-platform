#!/usr/bin/env python3
"""Check explicit commercial approval; never modify a deployment."""
import json
from pathlib import Path
import sys

REQUIRED = {"n8n", "metabase", "matomo", "chatwoot", "horilla"}

def blockers(data):
    entries = data["components"]
    names = [entry["service"] for entry in entries]
    if len(names) != len(set(names)) or set(names) != REQUIRED:
        raise ValueError("Component inventory must contain each expected application once")
    return [entry["service"] for entry in entries
            if entry.get("status") != "approved"
            or not all(entry.get(key) for key in ("license_evidence", "branding_evidence", "reviewed_version"))]

def main():
    path = Path(__file__).resolve().parents[1] / "config/commercial-components.json"
    try:
        pending = blockers(json.loads(path.read_text()))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Invalid commercial inventory: {exc}", file=sys.stderr)
        return 1
    for service in pending:
        print(f"NOT APPROVED: {service}")
    print("Commercial release blocked" if pending else "Recorded component approvals complete; deployment verification still required")
    return int(bool(pending))

if __name__ == "__main__":
    sys.exit(main())
