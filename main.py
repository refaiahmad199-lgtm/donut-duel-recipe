import os

TEXT = """Tangzhong Potato Donuts (12)
Tangzhong: whisk 20g bread flour + 100g milk, cook to 65°C until glossy paste; cool.
Dough: 380g bread flour, 60g sugar, 7g instant yeast, 5g salt, 1/4 tsp nutmeg, 20g milk powder, 100g riced boiled potato, 1 egg (50g), 120g warm milk (35°C), 50g soft butter, all tangzhong.
Bloom yeast in the warm milk + pinch of sugar 5 min until foamy. Mix dry, add wet except butter; knead 5 min, add butter, knead 8 min to windowpane, dough 26°C. Rise 60 min until doubled.
Roll 12mm, cut 8cm rings + 2.5cm holes; proof on floured parchment 35–40 min until puffy and a poke springs back slowly.
Fry in 175°C neutral oil, 60–75 sec/side, max 4 at once to hold temp; drain 2 min on rack — white ring means proof was right.
Glaze: whisk 250g powdered sugar, 60g milk, 5g vanilla, pinch salt; dip warm donuts 3 sec, lift, twist, set 10 min until shell cracks when bitten."""


def save():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    save()
