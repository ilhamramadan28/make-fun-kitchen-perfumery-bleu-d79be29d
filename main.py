import os

TEXT = """Blue Kitchen, 30.0 g (20% perfume)
Top: lemon 1.2 g, mint 0.4 g
Heart: grapefruit 1.0 g, ginger 0.8 g
Base: cedarwood 1.0 g, sandalwood 1.2 g, incense 0.4 g
Oils total 6.0 g + perfumer's alcohol 24.0 g = 30.0 g.
Mint and incense stay low so they lift and smoke without taking over; the woods give the clean, lasting Bleu-style drydown.
1. On a 0.1 g scale, weigh cosmetic-grade base, then heart, then top oils into a clean glass bottle. Swirl.
2. Add the alcohol slowly, cap, and roll gently until clear.
3. Macerate 14 days in a dark, cool cupboard, swirling daily; keep capped, away from heat and flame.
Patch test: dab one drop of the diluted perfume on your inner forearm, wait 24 hours, and skip it if skin turns red or itchy; keep citrus-sprayed skin out of strong sun.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
