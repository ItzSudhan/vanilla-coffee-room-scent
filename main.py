"""Write the vanilla-coffee room scent recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 800

ENTRY = """Velvet Café Simmer Pot
Room scent only: not for skin or drinking.

YOU NEED
500 ml water
12 g coffee beans, cracked under a mug
15 ml vanilla extract (5 ml now, 10 ml at 1 hour)
2 green cardamom pods, cracked
1 strip orange peel, 5 x 2 cm, no pith

STEPS
1. Put all but the later 10 ml vanilla in a small pan.
2. Heat until it just steams, then hold on the lowest heat. Never boil: boiled coffee smells burnt.
3. At 1 hour add the last 10 ml vanilla and 150 ml hot water: vanilla fades faster than coffee.
4. When half is gone, add 200 ml hot water. Switch off when you leave the room.
5. Coffee too loud? Add 5 ml vanilla. Too sweet? Add 4 beans.

SCENT
Fresh espresso folded into warm vanilla custard. Cardamom adds cool, creamy spice and orange a faint bright edge: a quiet hotel café at 7 a.m.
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
