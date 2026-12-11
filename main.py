"""Baccarat Rouge 540 home recipe entry (Make Fun, Akun 1).

Self-review vs champion texts (documented in builder session):
- Sauvage #1: layer skeleton %, explicit dilution math, timeline,
  troubleshooting, safety -> matched (25/35/40%, 6+24=30g at 20%).
- Sauvage #2 (992 chars): grams per layer, base first, 35C bath,
  maceration, safety -> beaten on where-to-buy, aroma timeline,
  troubleshooting and settled cue, which it lacks.
- Perfume #1: dense drops, base->heart->top, 4-week maceration
  -> beaten on completeness (all 9 public notes, storage, wear).
Sums: TOP 0.60+0.90=1.50g, HEART 1.50+0.60=2.10g,
BASE 0.60+0.30+0.60+0.60+0.30=2.40g; total 6.00g = 20% of 30g.
"""

import os

ENTRY = """Baccarat Rouge 540 at home (original inspired-by, not commercial formula): saffron glow, amberwood, sugared fir.
30g EDP, 20%: 6.00g conc. + 24.00g ethanol 96%. Perfumery supplier (10% noted); 0.01g scale, amber bottle.
TOP 25%: saffron accord 0.60g; jasmine abs. 10% 0.90g
HEART 35%: amberwood accord 10% 1.50g; ambergris accord 10% 0.60g
BASE 40%: fir balsam abs. 10% 0.60g; cedar oil 0.30g; ethyl maltol (sugar-cane) 10% 0.60g; ambroxan 0.60g; oakmoss abs. 10% 0.30g
1 Weigh BASE+HEART, add half ethanol, 35C bath, swirl till clear. 2 Add TOP last + rest; cap, shake 1 min.
3 Macerate cool/dark 4 weeks (shake daily wk1, then weekly); ready=no alcohol blast. Chill 24h, filter, rest 48h, label date.
Wear 2 sprays, pulse points, no rub. 0-15m saffron/jasmine, 1-3h amberwood, 6h+ sweet fir-cedar. Too sweet: ethyl maltol 0.40g next; flat top: saffron +0.15g.
Safety: IFRA limits; patch-test 24-48h; never wear neat; flammable. Store cool/dark upright, from children; use within 12 months."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
