#!/usr/bin/env python3
"""Generate the illustrative eye diagram used in the home-page hero.

Writes _includes/eye.svg. Colors come from CSS classes in assets/css/site.css,
so the same SVG works in light and dark mode.

Run from the repository root:
    python3 scripts/make_eye_svg.py
"""
import random
from pathlib import Path

W, H = 480, 300
HIGH, LOW = 80.0, 220.0          # logic levels (SVG y grows downward)
X1, X2 = 72.0, 408.0             # crossing points; one full eye centered at x = 240
HALF = 66.0                      # half-width of a transition
TRACES = 38
SEED = 20261212


def level(bit, rng):
    """Logic level with a little ISI noise."""
    base = HIGH if bit else LOW
    return base + rng.gauss(0, 4.2)


def trace(rng):
    bits = [rng.random() < 0.5 for _ in range(3)]
    ys = [level(b, rng) for b in bits]
    d = [f"M -8 {ys[0]:.1f}"]
    for i, xc in enumerate((X1, X2)):
        xc += rng.gauss(0, 4.0)                      # random jitter on the crossing
        w = HALF + rng.gauss(0, 3.0)
        ya, yb = ys[i], ys[i + 1]
        d.append(f"L {xc - w:.1f} {ya:.1f}")
        if bits[i] != bits[i + 1]:                   # transition: S-curve through mid-level
            d.append(f"C {xc - 0.12 * w:.1f} {ya:.1f} {xc + 0.12 * w:.1f} {yb:.1f} {xc + w:.1f} {yb:.1f}")
        else:                                        # no transition: small ISI dip toward mid-level
            dip = rng.uniform(4, 13) * (1 if bits[i] else -1)
            d.append(f"C {xc - 0.3 * w:.1f} {ya + dip:.1f} {xc + 0.3 * w:.1f} {yb + dip:.1f} {xc + w:.1f} {yb:.1f}")
    d.append(f"L {W + 8} {ys[-1]:.1f}")
    return " ".join(d)


def graticule():
    out = []
    for i in range(1, 10):                           # 10 horizontal divisions
        x = i * W / 10
        out.append(f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{H}"/>')
    for j in range(1, 8):                            # 8 vertical divisions
        y = j * H / 8
        out.append(f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}"/>')
    ticks = []
    for k in range(1, 50):                           # minor ticks on the center axes
        x = k * W / 50
        ticks.append(f'<line x1="{x:.1f}" y1="{H/2 - 3:.1f}" x2="{x:.1f}" y2="{H/2 + 3:.1f}"/>')
    for k in range(1, 40):
        y = k * H / 40
        ticks.append(f'<line x1="{W/2 - 3:.1f}" y1="{y:.1f}" x2="{W/2 + 3:.1f}" y2="{y:.1f}"/>')
    return "\n    ".join(out), "\n    ".join(ticks)


def main():
    rng = random.Random(SEED)
    paths = "\n    ".join(f'<path pathLength="1" d="{trace(rng)}"/>' for _ in range(TRACES))
    grid, ticks = graticule()
    svg = f'''<svg class="eye" viewBox="0 0 {W} {H}" role="img" aria-labelledby="eye-title eye-desc" xmlns="http://www.w3.org/2000/svg">
  <title id="eye-title">Illustrative eye diagram</title>
  <desc id="eye-desc">Overlaid signal transitions forming an open eye, with a hexagonal mask and eye-height and eye-width markers. Generated, not measured.</desc>
  <g class="eye__grid" fill="none">
    {grid}
  </g>
  <g class="eye__ticks" fill="none">
    {ticks}
  </g>
  <g class="eye__traces" fill="none">
    {paths}
  </g>
  <g class="eye__mask">
    <polygon points="168,150 196,121 284,121 312,150 284,179 196,179"/>
  </g>
  <g class="eye__marks">
    <line x1="240" y1="98" x2="240" y2="202"/>
    <line x1="234" y1="98" x2="246" y2="98"/>
    <line x1="234" y1="202" x2="246" y2="202"/>
    <line x1="146" y1="150" x2="334" y2="150" class="eye__ew"/>
    <line x1="146" y1="144" x2="146" y2="156"/>
    <line x1="334" y1="144" x2="334" y2="156"/>
    <text x="247" y="111">EH</text>
    <text x="316" y="142">EW</text>
  </g>
</svg>
'''
    out = Path(__file__).resolve().parent.parent / "_includes" / "eye.svg"
    out.write_text(svg)
    print(f"wrote {out} ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()
