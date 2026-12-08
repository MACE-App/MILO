#!/usr/bin/env python3
"""Quick checks for MILO templates that need nothing but Python.

The full check (regexes, columns, colors — exactly as MILO loads them) is
`MILO templates check`, which the workflow runs with the latest MILO release.
This one catches the common mistakes before that, and still runs when no
release is available.

Usage: check_templates.py Templates
"""
import json
import os
import sys

REQUIRED = ["id", "name", "vendor", "linePattern", "columns", "rules"]
ACTIONS = os.environ.get("GITHUB_ACTIONS") == "true"
errors = 0


def problem(path, message):
    global errors
    errors += 1
    print(f"::error file={path}::{message}" if ACTIONS else f"{path}: {message}")


def main(root):
    ids = {}
    count = 0
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for name in sorted(files):
            path = os.path.join(folder, name)
            if name.startswith(".") or (folder == root and name == "README.md"):
                continue
            if not name.endswith(".json"):
                problem(path, "only .json templates go in Templates/ (put sample lines in the pull request instead)")
                continue
            count += 1
            if folder == root:
                problem(path, "put the template in a folder named after its \"vendor\", e.g. Templates/jamf/")
            try:
                with open(path, encoding="utf-8") as f:
                    t = json.load(f)
            except (ValueError, UnicodeDecodeError) as e:
                problem(path, f"not valid JSON: {e}")
                continue
            if not isinstance(t, dict):
                problem(path, "should be a JSON object ({ … })")
                continue
            for key in REQUIRED:
                if key not in t:
                    problem(path, f"missing \"{key}\"")
            for key in ("id", "name", "vendor", "linePattern"):
                if key in t and (not isinstance(t[key], str) or not t[key].strip()):
                    problem(path, f"\"{key}\" should be a non-empty string")
            if isinstance(t.get("vendor"), str) and folder != root and os.path.basename(folder) != t["vendor"]:
                problem(path, f"should be in Templates/{t['vendor']}/ (its \"vendor\")")
            tid = t.get("id")
            if isinstance(tid, str):
                if tid in ids:
                    problem(path, f"id \"{tid}\" is already used by {ids[tid]}")
                else:
                    ids[tid] = path
    print(f"Checked {count} templates: {errors} error(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "Templates"))
