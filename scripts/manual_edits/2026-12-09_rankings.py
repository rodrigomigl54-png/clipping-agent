"""Ranking clips 2026-12-09 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  bh        Silky "Stuck In Beverly Hills With JasonTheWeen.." (ZSXat8wHj1c) — "pay pig"/OnlyFans talk left out  [CORE]
  skipped   Adapt "CORE Reunites!" (pUEDglpOHlU) — same event as gm
  gm        Marlon "CORE Pulled Up To Gentle Monster!" (Sx77lP8UocI) — Gemini smart-glasses demos  [CORE]
  bts       Kai "Road To Doomsday | Behind The Scenes" (NqY_ixVT6Ak) — only Kai on set, no Marvel trailer footage/music  [AMP]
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
    "gm": dict(
        id="core_ranking_marlon_gentle_monster", src_dir=SRC, src="marlon_gm", out_dir=CORE,
        title=["Ranking {Marlon}'s", "Smart Glasses Moments"], sub=("(last one ", "🫂"),
        moments=[
            dict(slot=4, label="Gemini speaks his Swedish accent", emoji="🇸🇪", parts=[(603.2, 613.2)]),
            dict(slot=5, label="It knew the horse was fake", emoji="🐴", parts=[(624.9, 627.4), (630.0, 639.6)]),
            dict(slot=3, label="\"Faces are redacted\"", emoji="🕶", parts=[(717.6, 731.4)]),
            dict(slot=2, label="\"Get him out the store\"", emoji="🚪", parts=[(738.7, 743.2), (2095.6, 2099.3)]),
            dict(slot=1, label="The CORE reunion", emoji="🫂", parts=[(98.0, 105.4)]),
        ],
        fix={"marlin,": "MARLON,", "marlin": "MARLON", "coreboys,": "CORE BOYS,"},
    ),
    "bts": dict(
        id="amp_ranking_kai_marvel_set", src_dir=SRC, src="kai_bts", out_dir=AMP,
        title=["Ranking {Kai}'s", "Marvel Set Moments"], sub=("(last one ", "🕷"),
        moments=[
            dict(slot=4, label="\"Can I speak to a manager?\"", emoji="📞", parts=[(403.7, 408.3), (470.8, 478.5)]),
            dict(slot=5, label="Same line, take after take", emoji="🎬", parts=[(392.1, 402.2)]),
            dict(slot=3, label="Calling the director from outside", emoji="🚪", parts=[(655.6, 661.8)]),
            dict(slot=2, label="Marvel movies on stream, no strike", emoji="📺", parts=[(292.2, 301.4)]),
            dict(slot=1, label="Spider-Man kid on the Avengers set", emoji="🕷", parts=[(24.1, 40.3)]),
        ],
        fix={"constant": "KAI", "at": "CENAT", "rizzo": "RUSSO,", "square": "SUPERHERO",
             "yay": "THIS", "hi": "HIGH"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
