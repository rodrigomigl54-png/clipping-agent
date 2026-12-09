"""Ranking clips 2026-12-09 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  bh        Silky "Stuck In Beverly Hills With JasonTheWeen.." (ZSXat8wHj1c) — "pay pig"/OnlyFans talk left out  [CORE]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-09")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-09")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-09")

SPECS = {
    "bh": dict(
        id="core_ranking_silky_jason_beverly_hills", src_dir=SRC, src="silky_bh", out_dir=CORE,
        title=["Ranking {Silky & Jason}'s", "Beverly Hills Moments"], sub=("(last one ", "🛍"),
        moments=[
            dict(slot=4, label="Chat picked Dollar Tree", emoji="💵", parts=[(877.0, 891.2)]),
            dict(slot=5, label="\"Jay, you said you knew everybody\"", emoji="🚪", parts=[(283.5, 294.6)]),
            dict(slot=3, label="Kicked out mid shopping spree", emoji="🎄", parts=[(622.0, 628.6), (648.0, 656.4)]),
            dict(slot=2, label="Little fan: \"You're my babysitter\"", emoji="👶", parts=[(1072.5, 1081.6), (1094.5, 1098.6)]),
            dict(slot=1, label="Silky Jr. for life", emoji="🫶", parts=[(1299.0, 1311.2)]),
        ],
        fix={"jason": "JASON", "wien": "WEEN", "brewing.": "RUINED.", "brewing": "RUINED"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
