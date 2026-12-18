import os

ENTRY = """Velvet Espresso Room Scent
Makes one small simmer pot, for the room only - never for skin.
You need: 500 ml water, 3 tbsp coarsely ground dark-roast coffee, 1 vanilla pod, split and scraped, 1 tbsp cocoa nibs, 2 tsp dark brown sugar, 1 strip orange peel (5 cm, no pith), 1 small cinnamon stick, a pinch of salt.
1. Add all to a small pan; bring to a gentle simmer, never a rolling boil.
2. Simmer uncovered on the lowest heat 20 minutes, topping up with 100 ml hot water if it halves.
3. Rest off the heat 5 minutes, then leave the warm pan in the room; revive with a 5-minute simmer. Discard after one day.
Scent: silky vanilla cream folded through fresh espresso, warmed by cocoa and orange, cinnamon only a whisper - rich, calm, never sugary or sharp."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
