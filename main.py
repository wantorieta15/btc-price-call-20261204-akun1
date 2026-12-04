"""Bitcoin Price Call: One Number, One Case (make.fun).

Writes a single 280-character-max BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt.

Method (mean-reversion / Fibonacci retracement):
  - Live market read, 4 Dec 2026 ~03:10 UTC (CoinGecko + Coinbase):
    BTC $52,425, down 11.6% in 24h; 3 Dec close $58,890.
  - The flush ran $59,890 -> $51,289 in 24 hours (an $8,601 drop),
    then $52,000 was defended twice and the hourly bounce to
    $53,677 shows sellers are tiring at the lows.
  - An oversold bounce retraces 38.2% of the $8,601 drop:
    $51,289 + 0.382 * $8,601 = $54,574.58, rounded to $54,575.
  - Risk: the call dies if $51,289 breaks; then $48,000 opens.
"""

import os

FORECAST = (
    "$54,575 at 21:00 WIB, 5 Dec 2026. Bitcoin flushed $59,890 to "
    "$51,289 in 24 hours, then held $52,000 twice; an oversold bounce "
    "retraces 38.2% of that $8,601 drop to $54,575. If $51,289 breaks, "
    "the call is dead and $48,000 opens."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
