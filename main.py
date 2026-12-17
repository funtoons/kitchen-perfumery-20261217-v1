import os

ENTRY = """Libre-Inspired Kitchen Perfume (one 25g bottle)
Original inspired-by blend, not the proprietary formula. Use a 0.01g scale.
Top: lavender oil 0.60g, mandarin oil 0.30g, blackcurrant absolute 0.10g, petitgrain oil 0.20g.
Heart: lavender oil 0.50g, orange blossom absolute 0.60g, jasmine absolute 0.30g.
Base: synthetic musk oil 0.50g, vanilla absolute 0.30g, cedar oil 0.20g, synthetic ambergris accord 0.10g.
Perfumer's alcohol 21.30g. Total 25.00g.
1. Weigh base, then heart, then top into a clean 30ml spray bottle, swirling after each group.
2. Add the alcohol, cap and shake 30 seconds.
3. Macerate 14 days in a dark cupboard, shake gently daily; rest 2 days before spraying.
Patch test: dab a little on your inner elbow and wait 24 hours; do not use if it itches, burns or reddens.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
