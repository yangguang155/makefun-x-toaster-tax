"""One-line excuse from a toaster with a very specific grudge.

The entry text is assembled from its three beats (the favoured
appliance, the sink-shaking, the tax) so the structure stays visible.
"""

import os
from pathlib import Path

# Final line: 153 characters (limit 160), one line, no trailing newline.
FAVOURED = "Your air fryer has Wi-Fi, a name\u2014Biscuit\u2014and salmon on Fridays"
GRUDGE = "I get shaken upside-down over the sink"
CONFESSION = "so yes, your 7 a.m. toast paid the household tax"


def build_entry() -> str:
    return f"{FAVOURED}; {GRUDGE}, {CONFESSION}."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
