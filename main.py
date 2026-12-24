"""The Funniest One-Line Excuse for Being Late to Work.

Writes exactly one excuse to /output/entry.txt (1-140 characters).
Pure standard library, no network.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late \u2014 overnight, my three backup alarms unionized, "
    "elected my snooze button, and went on strike."
)


def main() -> None:
    # Explicit checks, not assert: they must survive `python3 -O`.
    if not 1 <= len(EXCUSE) <= 140 or EXCUSE.strip() != EXCUSE or "\n" in EXCUSE:
        raise ValueError(f"excuse must be one trimmed line of 1-140 chars: {EXCUSE!r}")

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(EXCUSE)
    except OSError as exc:
        # Local runs outside the harness sandbox may not allow /output.
        # Warn loudly (a silent fallback would hide a harness failure) and
        # write next to this script, not into whatever the CWD happens to be.
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        print(f"warning: cannot write {output_path} ({exc}); wrote {fallback}", file=sys.stderr)
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(EXCUSE)

    print(EXCUSE)


if __name__ == "__main__":
    main()
