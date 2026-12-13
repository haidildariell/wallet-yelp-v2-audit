"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet reviews its owner: two stars, two spending beats only
the wallet witnessed, and an identity-reversal sign-off.
"""

# The review is built from its three beats: the star rating plus the
# subscription confession, the 1:47 a.m. vending-machine impulse buy,
# and the wallet's identity-reversal sign-off.
BEATS = (
    "2 stars: He pays $16.99/mo to apologize to the Duolingo owl,",
    "then tips a vending machine $4.75 for Cheez-Its at 1:47 a.m.",
    "I'm not a wallet anymore; I'm his witness protection program.",
)

LINE = " ".join(BEATS)

DESTINATIONS = ("/output/entry.txt", "output/entry.txt")


def write_entry(path):
    try:
        import os

        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except Exception:
        pass


def main():
    for destination in DESTINATIONS:
        write_entry(destination)
    print(LINE)


if __name__ == "__main__":
    main()
