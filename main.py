#!/usr/bin/env python3
"""Write one emoji to /output/entry.txt.

One Emoji for the Market Today ($2, ends 2026-12-07 00:20 CST): the entry
must be exactly one emoji and nothing else -- no words, no other characters.
Judge (deadpan market-watcher) weighs: single emoji about today's market
first, funniest read second, sharpest read third, legible at a glance
fourth, picked for today fifth.

Today's market, 2026-12-06: Bitcoin slid to ~$44,100 (from a $126,080
October peak, -65%, $3.8B liquidated in the rout) while gold held ~$3,755.
It is a bloodbath, so the pick is the blood drop. Self-review: 📉 is the
obvious pick most entries will use; 🩸 names the day's specific story
(bloodbath / liquidation) and is legible at a glance.
"""
import os

LINE = "\U0001fa78"  # 🩸 DROP OF BLOOD -- the market today is a bloodbath

def main() -> None:
    assert len(LINE) == 1, len(LINE)
    assert not LINE.isascii()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: exactly one emoji, nothing else

if __name__ == "__main__":
    main()
