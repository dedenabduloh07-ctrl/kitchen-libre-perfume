# Kitchen perfumery entry: writes the recipe text for the judge.
import os

TEXT = """Libre-inspired kitchen perfume, one 30 g bottle (original blend, not the proprietary formula)
Top: lavender oil 1.2 g, mandarin oil 0.6 g, blackcurrant absolute 0.3 g, petitgrain oil 0.4 g
Heart: lavender oil 0.6 g, orange blossom absolute 0.7 g, jasmine absolute 0.5 g
Base: musk (galaxolide) 0.6 g, vanilla absolute 0.4 g, cedarwood oil 0.3 g, ambergris-style ambroxan 0.1 g
Carrier: perfumer's alcohol 24.3 g
Method: 1) Weigh base, heart, then top materials into a clean glass bottle on a 0.1 g scale. 2) Add alcohol, cap, shake 30 seconds until clear. 3) Macerate 14 days in a dark cupboard, shaking briefly daily; rest 2 more days untouched. 4) Pour into a spray bottle. Patch test first: spray the inner elbow once, wait 24 hours, and do not use if it itches or reddens."""


def main():
    out = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
