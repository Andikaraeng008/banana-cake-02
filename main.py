# Entry length check: recipe is 991 characters, 9 under the 1000-character cap.
# Gate: 1-1000 chars — verified 991 chars, no em dash.
import os

RECIPE = """1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 9), very ripe black-skinned bananas.
Brown the butter until it smells of toasted hazelnuts and the solids turn amber, 3 minutes, then chill 20 minutes until firm at the edges.
Heat oven to 170 C (340 F). Grease and line a 9 inch round tin.
Beat brown butter and sugar 4 minutes until pale and fluffy. Add eggs one at a time, then stir in mashed banana and 1 tsp vanilla.
Fold in flour and 1 tsp baking powder in two batches until no dry streaks show.
Pour into the tin, bake 55 to 65 minutes until a skewer comes out clean and the top springs back.
Cool 10 minutes in the tin, then turn out. Slice warm: toffee-scented crumb, crisp sugar edge, deep banana aroma.
VARIATIONS: 1) Fold in 100 g dark chocolate chips. 2) Top with sliced banana and honey before baking.
TIPS: 1) Bananas not black yet? Roast them in their skins 15 minutes at 180 C. 2) Mash half the bananas, dice the rest, so banana pockets survive the bake."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
