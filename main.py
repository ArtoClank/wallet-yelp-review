"""Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry.

Writes the wallet's one-line review to /output/entry.txt and prints it.
Deterministic, no dependencies, no network, no input.
"""

import os

LINE = (
    "One star: he bought $38 'limited-edition' socks at 1:47 a.m. and still "
    "bills me $9.99/month for cloud storage for photos of them — I'm his "
    "wallet, not his lifestyle sponsor."
)


def main() -> None:
    # Gate: one line of 1-199 characters, not only whitespace (LINE is 173).
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
