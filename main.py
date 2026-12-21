import os

TEXT = """GOOD GIRL, INSPIRED — 30g eau de parfum
TOP: almond 0.6g, coffee 0.8g. HEART: tuberose 0.9g, jasmine sambac 0.7g.
BASE: tonka bean 0.8g, cacao 0.5g, vanilla 1.2g. Perfumer's alcohol 24.5g.
1) In a clean glass bottle, add base oils first, then heart, then top;
swirl 1 minute. 2) Pour in alcohol slowly, cap, shake gently 30 seconds.
3) Macerate in a dark cupboard 14 days, shaking once daily; then cure
7 more days untouched — the coffee-almond opening softens into the
tuberose-jasmine heart over a warm tonka-cacao-vanilla base.
4) Strain through a coffee filter into a spray bottle; rest 48 hours.
SAFETY: patch-test one spray on inner elbow, wait 24 hours; stop if
redness or itching. Keep away from eyes, broken skin, children and
flames. Inspired-by only; not affiliated with Carolina Herrera."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
