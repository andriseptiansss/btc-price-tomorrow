"""Bitcoin price call for 7 Dec 2026 (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one exact BTC price in USD for the Binance BTC/USDT daily close at
00:00 UTC 7 Dec 2026, plus one sentence of reasoning.

Deterministic: no network, no clock, no randomness. The call itself is
two constants at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The call (edit these two constants to change the entry) ---
BTC_PRICE_USD = 45200
REASON = (
    "BTC retests the 45,380 24-hour high after the 15-minute breakout "
    "from 43,964 holds above 44,800 support."
)

TEXT = (
    f"Binance BTC/USDT daily close, 00:00 UTC 7 Dec 2026: "
    f"${BTC_PRICE_USD:,}. {REASON}"
)


# The bounty scores one short text: one price plus one reason.
# Fail loudly instead of submitting an empty or over-long entry.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 280


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
