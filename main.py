"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula to /output/entry.txt. Deterministic, stdlib only.
"""

import hashlib
import os
import tempfile

ENTRY = (
    "HOOK 0-2s: freeze frame: alarm 06:00 over wallet +$47; "
    "on-screen+voice: 'My AI made $47 while I slept.' "
    "Loop: 'One trade nearly killed it.' "
    "CAPTIONS: word-by-word Anton bold white bottom-centre; "
    "numbers green, verbs yellow \u2014 eyes chase money. "
    "RETENTION: 3-10 agent log 02:00/03:30/05:00, 1 line each; "
    "11-20 the failure; 21-27 balance; "
    "28-30 payoff: 'Tomorrow: can it survive a red day?' "
    "Re-hook every 8s with a fresh number. "
    "TOOLS: GPT-4o script; ElevenLabs Adam 0.7; "
    "CapCut captions bold 48pt; Descript cut <0.2s gaps. "
    "SERIES: same hook, captions, 8s re-hook; "
    "only balance + question change."
)


def main():
    # Gate: the sealed scorer accepts 1 to 600 characters of non-blank text.
    if not 1 <= len(ENTRY) <= 600:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-600 gate")
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write, then read back and verify byte-for-byte.
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch")
    md5 = hashlib.md5(written.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(ENTRY)} chars, md5 {md5})")


if __name__ == "__main__":
    main()
