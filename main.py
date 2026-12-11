# SPDX-License-Identifier: MIT
"""Sauvage-style two-jar blend with bottled blotter check; writes /output/entry.txt."""
from pathlib import Path

TEXT = (
    "Two jars, one 30 ml Sauvage-style bottle. Jar one, heart only: ground Sichuan pepper 2.1 g, "
    "lavender buds 2.0 g and crushed star anise 0.6 g in 15 ml perfumers alcohol. Seal dark 21 days, "
    "shake daily, strain through a coffee filter, press the solids dry. Jar two, base only: stir "
    "ambroxan 0.5 g into 9 ml perfumers alcohol till clear, add vanilla absolute 1.0 ml, rest dark 48 hours. "
    "Day 21: marry the strained heart with jar two, now add Calabrian bergamot 4.0 ml fresh, rest sealed "
    "48 hours. Bottle 12 ml of that marriage with 18 ml plain perfumers alcohol to 30 ml, about 12% scent. "
    "Dip a blotter now and again at 8 hours; if the pepper dies before the lavender, stir in bergamot 0.2 ml, "
    "cap 48 hours. Patch test on skin 24 hours first; alcohol is flammable, keep from flame, mix by an open "
    "window, store sealed cool and dark. Tape the batch date round the neck"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
