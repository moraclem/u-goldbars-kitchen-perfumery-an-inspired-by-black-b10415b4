import os

INGREDIENTS = [
    ("black coffee CO2 extract", 2.6),
    ("vanilla oleoresin accord", 1.9),
    ("jasmine fragrance accord", 0.7),
    ("orange blossom accord", 0.6),
    ("pear fragrance accord", 0.5),
    ("pink pepper CO2 extract", 0.2),
    ("patchouli oil", 0.8),
    ("cedarwood oil", 0.7),
]
ALCOHOL_G = 42.0

RECIPE = """Black Opium-inspired 50.0g batch, 16% EdP: black coffee 2.6g leads vanilla 1.9g
Safety: check each material against IFRA Category 4 and its supplier maximum; use the lower. Patch test finished spray on inner elbow for 24h; stop and wash off if burning, itching or redness appears.
Weigh on a 0.1g scale into amber glass. Base: patchouli oil 0.8g, cedarwood oil 0.7g, vanilla oleoresin accord 1.9g, black coffee CO2 extract 2.6g (scale 6.0g). Heart: jasmine fragrance accord 0.7g, orange blossom accord 0.6g (7.3g). Top: pear fragrance accord 0.5g, pink pepper CO2 extract 0.2g (concentrate 8.0g). Stir 1 min: coffee dark, roasted, bitter over vanilla, never milky or cake-sweet.
Add perfumer's alcohol 42.0g slowly (batch 50.0g), cap, shake 30 sec. Macerate 21 days dark/cool, shake daily, sniff days 3, 10, 21 as bitter coffee settles into vanilla. Rest/cure 7 more days untouched, then bottle. Never fix harshness with extra sweet vanilla; age longer instead. Patch test again before wearing."""


def main():
    concentrate = round(sum(g for _, g in INGREDIENTS), 1)
    batch = round(concentrate + ALCOHOL_G, 1)
    assert concentrate == 8.0, concentrate
    assert batch == 50.0, batch
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    for note in ("black coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in RECIPE.lower(), note
    assert "patch test" in RECIPE.lower()
    assert "macerate" in RECIPE.lower()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"chars={len(RECIPE)} concentrate={concentrate}g batch={batch}g")


if __name__ == "__main__":
    main()
