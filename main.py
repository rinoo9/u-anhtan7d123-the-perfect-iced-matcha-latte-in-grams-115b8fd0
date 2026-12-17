import os

ENTRY = """The Perfect Iced Matcha Latte — 346.2g, no guesswork

4g ceremonial-grade matcha, sifted
40g water at 75°C (boiling water makes it bitter)
12g honey
0.2g fine sea salt
190g cold whole milk
100g ice, 3 large cubes

1. Whisk matcha and water in a W for 20 seconds, until jade foam and no clumps.
2. Stir in the honey and salt — salt makes sweetness read louder, so 12g is enough.
3. Ice in a tall glass, milk over it, then float the matcha slowly over the back of a spoon.
4. Give the two-tone layer 10 seconds, stir once, finish within 5 minutes before meltwater thins it.

Swaps: oat milk -> honey 8g (oats are sweeter). Stronger -> matcha 5g, water 50g, milk 180g. Less sweet -> honey 6g, never zero: unsweetened matcha turns grassy against cold milk.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
