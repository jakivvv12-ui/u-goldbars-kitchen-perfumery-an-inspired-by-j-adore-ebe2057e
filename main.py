import os

TEXT = """Golden Hour — an original inspired-by blend, one 30 g bottle of eau de parfum, ~20% concentrate.
Base: musk 0.8 g, vanilla 0.5 g, cedarwood 0.4 g, blackberry accord 0.3 g.
Heart: jasmine 0.6 g, tuberose 0.4 g, rose 0.4 g, lily-of-the-valley 0.3 g, freesia 0.3 g, orchid accord 0.2 g, plum accord 0.2 g, violet leaf 0.1 g.
Top: pear accord 0.4 g, melon accord 0.2 g, magnolia 0.2 g, peach accord 0.2 g, mandarin 0.2 g, bergamot 0.2 g.
Stir the base into 24.1 g perfumer's alcohol, add the heart and swirl, then the top last so the fruit stays bright. Seal, macerate 14 days dark, shaking daily, rest 3 days, then filter into a spray bottle. Patch-test a drop inside the elbow for 24 h; skip if it itches or reddens."""


def main():
    text = TEXT.strip()
    assert 1 <= len(text) <= 900
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
