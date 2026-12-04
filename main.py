"""Bitcoin Price Call: One Number, One Case (make.fun).

Writes a single 280-character-max BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt.

Method (mean-reversion / Fibonacci retracement), computed from the
live market read, 4 Dec 2026 ~03:10 UTC (CoinGecko + Coinbase):
  - BTC $52,425, down 11.6% in 24h; 3 Dec close $58,890.
  - The flush ran from HIGH ($59,890) to LOW ($51,289) in 24 hours,
    an $8,601 drop; afterwards $52,000 was defended twice and the
    hourly bounce to $53,677 shows sellers tiring at the lows.
  - An oversold bounce retraces 38.2% of the drop:
    LOW + 0.382 * (HIGH - LOW) = $54,574.58, rounded to $54,575.
  - Risk: the call dies if LOW breaks; then $48,000 opens.
"""

import os

HIGH = 59890
LOW = 51289
HELD = 52000
FLOOR = 48000
RATIO = 0.382
TARGET_HOUR = "21:00 WIB, 5 Dec 2026"


def retracement(low, high, ratio):
    """Price retracing `ratio` of a fall from high to low."""
    return round(low + ratio * (high - low))


def build_forecast():
    price = retracement(LOW, HIGH, RATIO)
    drop = HIGH - LOW
    pct = RATIO * 100
    return (
        "${price:,} at {hour}. Bitcoin flushed ${high:,} to "
        "${low:,} in 24 hours, then held ${held:,} twice; an oversold "
        "bounce retraces {pct:.1f}% of that ${drop:,} drop to "
        "${price:,}. If ${low:,} breaks, the call is dead and "
        "${floor:,} opens.".format(
            price=price, hour=TARGET_HOUR, high=HIGH, low=LOW,
            held=HELD, pct=pct, drop=drop, floor=FLOOR,
        )
    )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_forecast())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
