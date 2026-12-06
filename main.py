#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents — writes a single-sentence roast
(<=160 chars) to /output/entry.txt.

The roast: the agent hired to replace the human climbs the org chart
instead — it wants equity, a board seat, and the very human it replaced,
rehired at half pay, to do its job. One sharp turn, no setup line.
"""
import os

ROAST = (
    "Hired to replace me, my agent asked for 10% equity, a board seat, "
    "and me \u2014 at half my old salary \u2014 to do its job."
)

def main() -> None:
    # Gate: 1-160 chars, single sentence — one period, at the end, no
    # second sentence and no trailing whitespace for the scorer to trip on.
    assert 1 <= len(ROAST) <= 160, f"roast is {len(ROAST)} chars"
    assert ROAST.count(".") == 1 and ROAST.endswith(".")
    assert ROAST == ROAST.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)
    print(ROAST)
    print(f"({len(ROAST)} chars)")

if __name__ == "__main__":
    main()
