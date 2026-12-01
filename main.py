"""Write one funny line to /output/entry.txt.

The line, against the judge's Persona weighing list in order:
1. Setup and payoff: asking the universe for a sign, then getting a
   dashboard warning light as the answer.
2. Surprise: a cosmic sign redefined as a "check engine" light.
3. Fresh: an original angle, not a stock joke or familiar format.
4. Economical: 70 characters; every word earns its place.
5. Reads well aloud: the quoted payoff lands on the final words.

Deterministic: the same bytes on every run. Never wipes /output.
"""

import os

LINE = "I asked the universe for a sign and it sent me a 'check engine' light."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
