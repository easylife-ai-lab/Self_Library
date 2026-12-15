#!/usr/bin/env python3
"""Small dependency-free frontmatter checker for PKBS Markdown files.

Usage:
  python validate_frontmatter.py MyBrain
It checks required keys and basic scalar/list shapes. It is not a full YAML parser.
"""
from pathlib import Path
import re
import sys
from datetime import date

REQUIRED = ("id", "title", "type", "status", "created", "updated", "schema_version")
LIST_FIELDS = ("tags", "source", "related", "aliases")
SCALAR_RE = re.compile(r'^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$')

def parse_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing opening ---"
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None, "missing closing ---"
    data = {}
    current_list = None
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("  - ") and current_list:
            data.setdefault(current_list, []).append(line[4:].strip().strip('"\''))
            continue
        m = SCALAR_RE.match(line)
        if not m:
            return None, f"unsupported YAML line: {line}"
        key, value = m.groups()
        current_list = None
        value = value.strip()
        if value == "[]":
            data[key] = []
        elif value == "":
            data[key] = ""
        elif value.startswith("[") and value.endswith("]"):
            data[key] = [x.strip().strip('"\'') for x in value[1:-1].split(",") if x.strip()]
        else:
            data[key] = value.strip('"\'')
        if key in LIST_FIELDS and value == "":
            data[key] = []
            current_list = key
    return data, None

def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    errors = 0
    checked = 0
    for path in root.rglob("*.md"):
        if any(part.startswith(".") for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        # README and system documentation need not all be knowledge records.
        if not text.startswith("---\n"):
            continue
        checked += 1
        data, err = parse_frontmatter(text)
        problems = []
        if err:
            problems.append(err)
        else:
            for key in REQUIRED:
                if not data.get(key):
                    problems.append(f"missing required field: {key}")
            for key in LIST_FIELDS:
                if key in data and not isinstance(data[key], list):
                    problems.append(f"{key} must be a YAML list")
            for key in ("created", "updated"):
                if data.get(key):
                    try:
                        date.fromisoformat(str(data[key]))
                    except ValueError:
                        problems.append(f"{key} must be YYYY-MM-DD")
            if data.get("schema_version") and data["schema_version"] != "1.0":
                problems.append("validator currently expects schema_version 1.0")
        if problems:
            errors += 1
            print(f"FAIL {path}: " + "; ".join(problems))
        else:
            print(f"OK   {path}")
    print(f"\nChecked {checked} Markdown files; {errors} failed.")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
