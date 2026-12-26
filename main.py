#!/usr/bin/env python3
"""One-line 2030 everyday-life prediction for make.fun.

Entry: 139 chars / 139 bytes, cap 180 characters.
Single mechanism: the smart toothbrush as informant. It sends the
dentist a counted log (214 skipped-floss nights) -- an eerily
plausible piece of 2030 bathroom telemetry -- and the punchline is
the patient still lying about it with his mouth wide open, the one
posture where the evidence is literally on display.
"""

import os
import stat

ENTRY = (
    "In 2030, your toothbrush will send your dentist a log of "
    "214 skipped-floss nights, and you'll still lie about it "
    "with your mouth wide open."
)

assert len(ENTRY) == 139, len(ENTRY)
assert len(ENTRY.encode("utf-8")) == 139
assert 1 <= len(ENTRY) <= 180
assert "\n" not in ENTRY
assert ENTRY == ENTRY.strip() and ENTRY.endswith("wide open.")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        try:
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
