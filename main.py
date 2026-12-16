"""Write a short inspired-by candle recipe to the grading output path."""

RECIPE = """Kitchen Candle: an inspired-by recipe
An original DIY blend built only from the public notes of Mahogany Teakwood, not a copy of its formula. One 200 g candle in a heatproof 240 ml jar (70 mm inside), leaving headspace.

Weigh on a kitchen scale:
- Container soy wax, 185 g (185+15=200 g)
- Candle fragrance oils, 15 g (8.1% of wax): rich mahogany 6 g, black teakwood 4 g, dark oak 3 g, frosted lavender 2 g. Woods lead; lavender is a cool accent.
- Tabbed ECO-10 cotton wick (for 70 mm soy)

1. Warm the jar; fix the wick dead centre with a wick bar.
2. Melt wax in a double boiler (no direct heat, no water) to 80°C/176°F by thermometer.
3. Off the heat, add the oils and stir slowly for 2 minutes.
4. Cool to 60°C/140°F and pour slowly; leave undisturbed until set.
5. Cure lidded, cool and dark: untouched for 24 hours, then 10-14 days before first lighting.

Safety: trim the wick to 6 mm before each burn and never leave it lit unattended.
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
