import os

ENTRY = """Midnight Tomato-Chickpea Shakshuka (serves 1, 12 minutes)
Need: 1 tbsp (15 ml) olive oil; 1/2 tsp each smoked paprika and cumin; 1/4 tsp each garlic powder and chilli flakes; 200 g canned tomatoes; 120 g drained canned chickpeas (+2 tbsp of their liquid); 1/2 tsp sugar; 1/4 tsp salt; 1 egg; 1 thick bread slice (50 g).
1. Warm oil in a small lidded pan on medium 30 seconds; stir in spices 20 seconds, until fragrant, not dark.
2. Add tomatoes, chickpeas, liquid, sugar and salt. Simmer uncovered 6 minutes, stirring twice, until a spoon leaves a brief trail.
3. Mash a quarter of the chickpeas in the pan. Make a shallow well, crack in the egg, cover, cook on low 3-4 minutes: white set, yolk glossy.
4. Toast bread while egg cooks; put in a bowl, spoon shakshuka over.
Pro tip: mashed chickpeas thicken the sauce without flour and stop the egg sinking; loosen with water 1 tbsp at a time if needed.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
