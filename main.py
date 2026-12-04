"""Bitcoin Price Call entry: writes one <=280-character BTC forecast.

Harness: program/v1 (python3.13, stdlib only, no network, deterministic).
Output: /output/entry.txt by default; override with argv[1] or the
ENTRY_OUTPUT environment variable for local tests.
"""

import os
import sys

# Final forecast (case A1, refreshed 2026-12-04 10:06 WIB): live-anchored
# arithmetic relief case. Spot $52,121 (Finnhub 03:01 UTC) + $2,202 average
# payroll move = $54,323, under the $54,759 resistance (R1); the $50,730
# crash low is the invalidation. Full source traceability in BUILD-NOTES.md
# of the competition workspace.
FORECAST = (
    "BTC $54,323 at 21:00 WIB, 5 Dec 2026. $60,177 to $50,730 flush "
    "(-15.7%, $1.9B longs wiped) overshot NSA 'no immediate threat' line; "
    "RSI 17; $54,382 bounce reclaimed $52,884 realized cost once. "
    "$52,121 + $2,202 payroll avg = $54,323, under $54,759 resistance. "
    "Dies below $50,730."
)

REQUIRED_MARKERS = ("$", "21:00 WIB", "5 Dec", "Dies")


def render() -> str:
    """Return the exact bytes-as-text the grader will read, newline included."""
    return FORECAST + "\n"


def validate(text: str) -> None:
    """Round-trip gate checks; raise SystemExit on any failure."""
    if not text.strip():
        raise SystemExit("forecast is empty")
    if len(text) > 279:
        raise SystemExit(f"forecast is {len(text)} chars, over the 279 target")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise SystemExit(f"forecast is missing marker {marker!r}")


def output_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = render()
    validate(text)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
