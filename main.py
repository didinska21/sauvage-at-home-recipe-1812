"""Sauvage at Home: one DIY recipe entry.

Writes the recipe text to /output/entry.txt (UTF-8, under the
1000-character gate) and prints its character count.
"""
import os

RECIPE = """Sauvage-inspired home blend (original, not Dior's formula).
Calabrian bergamot top, bright/sparkling; Sichuan pepper, lavender, star anise heart, clean/peppered; ambroxan, vanilla base, mineral-woody, softly sweet.
Concentrate 2.00 g = 100% (EO = essential oil): bergamot FCF (bergapten-free) EO 0.70 g/35%; lavender EO 0.50 g/25%; Sichuan pepper EO 0.16 g/8%; star anise EO 0.06 g/3%; ambroxan 20% in ethanol 0.44 g/22%; vanillin 10% in ethanol 0.14 g/7%.
Vial, 0.01 g scale, base first: ambroxan + vanillin, swirl clear; then lavender, pepper, anise; bergamot last. Seal, rest 48 h. Add 8.00 g perfumer's alcohol (96% ethanol) = 10.00 g at 20% concentrate (eau de parfum).
Macerate 3 weeks dark/cool; shake every few days; test weeks 1/2/3. Cloudy? Chill 24 h, coffee-filter.
Safety: patch-test inner elbow, wait 24 h, stop if irritated; check SDS/IFRA limits. Alcohol flammable: no flame/heat/sparks; ventilate, gloves, keep from eyes/children/broken skin. Store upright/dark/cool, date-labelled."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(len(RECIPE))


if __name__ == "__main__":
    main()
