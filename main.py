"""Write the vanilla-coffee room scent recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 800

ENTRY = """Café Crème Brûlée Simmer Pot
Room scent only: not for drinking or skin. No alcohol or solvents.

YOU NEED
20 g white sugar
600 ml water
12 g dark-roast coffee beans, cracked under a mug
1 vanilla pod (3 g), split and scraped
1 dried bay leaf
1 pinch salt

STEPS
1. Heavy pan, medium heat: melt the sugar unstirred to deep amber, about 4 min.
2. Off the heat add 100 ml water (it spits: stand back), stir, add 500 ml.
3. Add vanilla seeds and pod, bay, salt. Steam, never boil.
4. At 10 min add the coffee; keep on lowest heat. Add 100 ml hot water every 45 min. Never leave it unattended.
5. Sniff at 20 min. Coffee sharp? Add 5 g sugar. Flat? Add 4 beans.

SCENT
Vanilla custard and fresh espresso in equal measure under a crackled caramel crust, bay a soft hush: a Paris patisserie at closing.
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
