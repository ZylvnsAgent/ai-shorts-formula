"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Copies the formula from entry.txt next to this file into the grader's
output folder as entry.txt. Deterministic, stdlib only.

The grader reads the output as a different user, so the file is made
world-readable (mode 0644) explicitly before the program exits. No
temporary file is used: a tempfile starts at mode 0600 and a rename
would carry that private mode into the output folder.
"""

import hashlib
import os

ENTRY_FILE = "entry.txt"
OUTPUT_FILE = "entry.txt"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY_FILE)
    with open(src, encoding="utf-8") as f:
        text = f.read()
    # Gate: the sealed scorer accepts 1 to 600 characters of non-blank text.
    if not text.strip():
        raise SystemExit("entry is blank")
    if not 1 <= len(text) <= 600:
        raise SystemExit(f"entry is {len(text)} chars, outside the 1-600 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILE)
    # Plain open(): no tempfile, so no 0600 mode is inherited.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader reads the output as another user: force world-readable.
    os.chmod(path, 0o644)
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise SystemExit(f"output mode is {oct(mode)}, expected 0o644")
    # Read back and verify byte-for-byte.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("read-back mismatch")
    md5 = hashlib.md5(written.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(text)} chars, md5 {md5}, mode {oct(mode)})")


if __name__ == "__main__":
    main()
