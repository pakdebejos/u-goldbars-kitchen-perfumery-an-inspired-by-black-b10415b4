"""Midnight Roast: one-line entry for make.fun.

The program writes exactly one line - a 30 g coffee-vanilla DIY perfume recipe with all eight Black Opium notes, maceration, curing and patch test - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 649 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = "Midnight Roast, 30 g: in an amber bottle dissolve 1.8 g vanillin and 0.6 g coffee absolute in 20 g perfumer's alcohol; add 0.35 g jasmine absolute, 0.25 g orange blossom absolute, 0.2 g pear accord, 0.08 g pink pepper oil, 0.45 g patchouli oil and 0.6 g cedarwood oil, then top to 30 g with alcohol. Stir, seal, macerate dark and cool 14 days, shaking daily; cure 7 more days untouched, chill and filter if cloudy. Patch-test one diluted drop on the inner elbow for 24 hours; keep off broken skin, away from eyes and flames. Bitter black coffee leads, vanilla warms without turning sweet, florals and pear lift, patchouli and cedar hold the drydown."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
