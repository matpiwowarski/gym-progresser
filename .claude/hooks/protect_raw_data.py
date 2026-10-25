#!/usr/bin/env python3
"""PreToolUse hook: data/raw/ is append-only. Block edits/overwrites of existing raw files."""
import json
import os
import sys

payload = json.load(sys.stdin)
tool_input = payload.get("tool_input", {})
path = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
project_dir = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
raw_dir = os.path.realpath(os.path.join(project_dir, "data", "raw"))
target = os.path.realpath(os.path.join(project_dir, path))

if target.startswith(raw_dir + os.sep) and os.path.exists(target):
    print(
        f"{path} is a raw training file (source of truth) and must not be modified. "
        "Add new data as a new file in data/raw/ instead.",
        file=sys.stderr,
    )
    sys.exit(2)
