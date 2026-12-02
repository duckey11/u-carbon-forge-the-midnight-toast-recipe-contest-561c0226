import os

RECIPE = (
    "Midnight Fire Honey Toast\n"
    "\n"
    "1 slice white bread, 1 tbsp peanut butter, 1 tsp honey, "
    "a pinch of chili flakes, a pinch of flaky sea salt.\n"
    "\n"
    "Toast the bread until golden and crisp at the edges, about 2 minutes. "
    "Spread the peanut butter thick while the toast is still hot, until soft "
    "and glossy. Drizzle the honey in ribbons, then scatter the "
    "chili flakes and sea salt. Bite in: crunchy outside, creamy and "
    "melting inside, sweet honey, warm chili heat, salty finish. "
    "Ready in 4 minutes, no pan needed."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
