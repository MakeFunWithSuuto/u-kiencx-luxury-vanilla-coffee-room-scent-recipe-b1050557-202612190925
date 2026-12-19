import os

ENTRY = """Creme Brulee Cafe Simmer Pot (room scent only; never on skin)

Ingredients: 500 ml water; 1 vanilla pod, split (no extract, no alcohol); 1 tbsp (7 g) medium-roast coffee beans; 1 cinnamon stick (5 cm); 3 cardamom pods, cracked; 5 cm orange peel strip, no pith; 1 tbsp (20 g) maple syrup; 1 pinch (about 1/8 tsp) sea salt.

1. Toast beans in a dry pan, medium heat, 2 minutes; crush coarsely.
2. Put everything in a 1-litre saucepan; bring to a bare simmer.
3. Lowest heat, uncovered, 2 hours; add 100 ml hot water whenever the water is under 3 cm deep. Never leave unattended.

Scent: roasted-coffee crema opens, vanilla custard rises beneath, brightened by orange zest. Cardamom and maple add a caramelised sugar crust, like a pastry counter at dawn. Coffee gives depth, vanilla roundness; neither shouts.
"""

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY.strip())
