"""Write the vanilla-coffee room scent recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 800

ENTRY = """Velvet Café Simmer Pot
Room scent only: never on skin, never to drink.

YOU NEED
500 ml water
12 g (2 tbsp) whole coffee beans, lightly cracked
15 ml vanilla extract (5 ml now, 10 ml later)
2 green cardamom pods, cracked
1 strip orange peel, 5 x 2 cm, no white pith

STEPS
1. Put everything but the later 10 ml vanilla in a small saucepan.
2. Heat until it just steams, then turn to the lowest setting. Never boil: boiled coffee smells burnt.
3. After 1 hour, add the last 10 ml vanilla and 150 ml hot water: vanilla fades faster than coffee.
4. Top up with hot water when half gone. Lasts 2-3 hours. Switch off when you leave the room.

SCENT
Fresh espresso folded into warm vanilla custard. Cardamom adds a cool, creamy spice and orange a faint bright edge: a quiet hotel café at 7 a.m.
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
