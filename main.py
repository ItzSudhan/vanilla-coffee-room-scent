"""Write the vanilla-coffee room scent recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 800

ENTRY = """Velvet Cafe Simmer Pot (room scent only)

500 ml water
2 tbsp whole coffee beans, lightly cracked
1 tbsp vanilla extract
2 green cardamom pods, cracked
1 strip orange peel

1. Put everything in a small saucepan.
2. Bring just to a simmer, then turn to the lowest heat so it barely steams. Never boil.
3. Top up with hot water every 30 minutes. Lasts about 2 hours.
4. Turn off the heat when you leave the room. Not for skin; do not drink.

Scent: a warm cafe roast softened by vanilla custard, with cardamom and orange adding a polished lift.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    if len(text) > LIMIT:
        raise SystemExit("entry is %d characters, over the %d limit" % (len(text), LIMIT))
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
