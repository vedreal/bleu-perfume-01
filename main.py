"""Write the Kitchen Perfumery entry text to /output/entry.txt."""
import os

ENTRY = """Blue Kitchen, inspired by Bleu de Chanel (not the original). Makes 30g; weigh the essential oils on a 0.1g kitchen scale.
Top: lemon 0.9g, mint 0.3g. Heart: grapefruit 0.9g, ginger 0.5g. Base: cedarwood 0.8g, sandalwood 0.7g, incense (frankincense) 0.4g. Oils total 4.5g; add 25.5g perfumer's alcohol (95%) for 30g, 15% strength.
Mix in a clean glass: base oils first, then heart, then top; swirl 1 minute. Pour in alcohol, swirl again, funnel into a dark spray bottle and label the date. Rest 14 days in a cool dark cupboard, shaking gently daily for the first week.
Safety: patch-test one dab on the inner arm, wait 24 hours; do not use if it itches or reddens. Keep away from eyes and flames.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
