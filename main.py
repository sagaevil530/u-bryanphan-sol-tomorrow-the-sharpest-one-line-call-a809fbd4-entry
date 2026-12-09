"""Write one sharp SOL/USD price call for tomorrow to /output/entry.txt.

The call is a fixed, deterministic sentence: an exact SOL/USD closing
price for December 10, 2026, plus the single catalyst behind it. It is
grounded in the verified market snapshot from December 9, 2026 (SOL
$62.23, up 2.5% in 24h): the call is a short squeeze, with perpetual
futures shorts covering once funding flips negative.
"""

import os

ENTRY = (
    "SOL closes December 10 at $68.40 as perp shorts rush to cover after "
    "funding flips negative, squeezing the crowded short book built on "
    "the dip below $62."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
