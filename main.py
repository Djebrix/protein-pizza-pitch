#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt. Python standard library only.
"""

import os

PITCH = (
    "One kilo of pizza, 120 grams of protein — and it still tastes like pizza. "
    "The crust is 300g Greek yoghurt kneaded with 200g self-raising flour: "
    "chewy, no yeast, no proving. Spread passata, then 200g light "
    "mozzarella, 120g shredded chicken breast, cherry tomatoes and spinach — "
    "all from one shop. Twenty minutes at 220C in a home oven and the cheese "
    "blisters, crisp edges, juicy middle. A quarter, 250g, packs 30g of "
    "protein: more than a chicken breast, at takeaway-slice price. Bake it "
    "tonight — gym food that never tastes like a compromise."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
