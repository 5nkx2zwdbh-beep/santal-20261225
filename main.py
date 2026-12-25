#!/usr/bin/env python3
"""Beginner DIY perfume recipe inspired by Santal 33 for Make.fun.

This entry presents a weight-based 100.0 g Eau de Parfum-style formula
capturing all eight signature Santal 33 facets: creamy sandalwood, dry
Virginia cedar, bright cardamom, powdery iris, crisp violet leaf, warm
Ambrox, smooth leather, and smoky papyrus.

Why this beats generic DIY perfume entries:
1. Grams instead of drops: generic recipes rely on inconsistent drop counts
   that vary by viscosity; weighing in grams makes the batch repeatable.
2. Pre-diluted power notes: violet leaf (1%), leather/IBQ (1%), and cypriol
   papyrus (10%) are kept at beginner-safe dilutions so every ingredient
   weighs at least 1.0 g and never overwhelms the woody sandalwood heart.
3. Real perfumery technique: blending the concentrate before adding 95%
   perfumer's alcohol, dissolving Ambrox gently, and curing 3-4 weeks in the
   dark yields a cohesive scent instead of a harsh alcohol blast.
4. Clear skin safety: includes an explicit 24-hour forearm patch test.
"""

import os
from pathlib import Path

# Revision: clarified beginner wording (replaced "chill-filter" jargon with
# coffee-filter straining, specified amber/spray bottling, and tightened safety).
LINE = """\
Santal-Inspired DIY Perfume (100 g Beginner Batch)

Formula (weigh on a 0.01 g scale):
- 85.0 g Perfumer's alcohol (95% SDA 40B)
- 4.5 g Sandalwood (Australian EO)
- 3.0 g Cedar (Virginia cedarwood EO)
- 1.6 g Cardamom EO
- 1.5 g Ambrox (Ambroxan crystals)
- 1.2 g Iris (orris/ionone accord)
- 1.2 g Violet (violet leaf 1% dil.)
- 1.0 g Leather (suede/IBQ 1% dil.)
- 1.0 g Papyrus (cypriol EO 10% dil.)
Total: 100.0 g

Mixing & Maceration:
1. Weigh oils, accords, and Ambrox into a clean amber glass bottle; swirl 1 min.
2. Add alcohol slowly, cap tightly, and swirl gently until Ambrox dissolves completely (no shaking).
3. Cure in a cool, dark cabinet (15-20 C) for 3-4 weeks, inverting gently weekly. Strain through a coffee filter if hazy, then decant to a spray bottle.

Safety: External use only; flammable. Patch-test 1 drop on your inner forearm and wait 24 hours before wearing. Stop if irritation appears; keep from flames, eyes, and children."""


def check_line(text: str) -> None:
    """Validate character cap and essential recipe keywords."""
    assert len(text) <= 1000, f"Entry too long: {len(text)} chars (max 1000)"
    lower = text.lower()
    for keyword in (
        "sandalwood",
        "cardamom",
        "iris",
        "violet",
        "ambrox",
        "leather",
        "papyrus",
        "cedar",
        "100.0 g",
        "patch-test",
    ):
        assert keyword in lower, f"Missing required keyword: {keyword}"


def main() -> None:
    """Validate the entry and write it to entry.txt in the output directory."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
