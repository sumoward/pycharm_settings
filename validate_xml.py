"""Check that every tracked settings XML file is well-formed."""

import os
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET


def main():
    root = Path(__file__).resolve().parent
    tracked = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "*.xml"], cwd=root
    )
    paths = [os.fsdecode(path) for path in tracked.split(b"\0") if path]
    if not paths:
        print("No tracked XML files found.", file=sys.stderr)
        return 1

    failed = False
    for path in paths:
        try:
            ET.parse(root / path)
        except (ET.ParseError, LookupError, ValueError, OSError) as exc:
            print(f"{path}: {exc}", file=sys.stderr)
            failed = True

    if failed:
        return 1
    print(f"Validated {len(paths)} tracked XML files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
