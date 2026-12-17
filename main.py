from pathlib import Path

ENTRY = """Libre-inspired perfume (original, not the proprietary formula), one 30.0g bottle
Carrier: perfumer's alcohol 23.4g
Top: mandarin oil 0.9g, blackcurrant bud absolute 0.3g, petitgrain oil 0.6g
Heart: lavender oil 1.5g, orange blossom absolute 0.9g, jasmine absolute 0.6g
Base: musk accord 0.6g, vanilla absolute 0.6g, cedarwood oil 0.3g, ambergris accord 0.3g
Total 30.0g; lavender and orange blossom lead.
Mix: In a clean 30ml glass spray bottle on a 0.1g scale, add alcohol, then base, heart and top, taring between each. Cap, swirl until clear; keep from flames.
Macerate capped in a dark cupboard 14 days, swirling daily for 7 days.
Safety: Patch-test one spray on inner elbow, wait 24 hours; do not use if red or itchy."""

def main() -> None:
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
