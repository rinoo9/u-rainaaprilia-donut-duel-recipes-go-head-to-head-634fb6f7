import os

# Brown-butter glazed brioche donuts: enriched dough, fried at 175C,
# dipped in a nutty brown-butter glaze while still warm.
ENTRY = """Brown-Butter Glazed Brioche Donuts (makes 8)

Dough: 250g bread flour, 40g sugar, 5g instant yeast, 5g salt, 120ml warm milk (40\u00b0C), 1 egg, 40g soft butter. Glaze: 60g brown butter, 120g icing sugar, 2 tbsp milk, pinch salt.

1. Mix flour, sugar, yeast, salt. Add milk and egg; knead 8 min until smooth. 2. Knead in butter, 5 min, until glossy. Cover; rise 1 hour until doubled. 3. Roll 1.5cm thick; cut 8 rings (8cm cutter, 2.5cm hole). Rest 30 min until puffy. 4. Fry in oil at 175\u00b0C, 90 sec per side, until golden. Drain on paper. 5. Brown the butter 3 min until nutty; whisk with sugar, milk, salt. Dip warm donuts; set 10 min."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
