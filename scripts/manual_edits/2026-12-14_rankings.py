"""Ranking clips 2026-12-14 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  lie       CORE "CORE TAKES A LIE DETECTOR TEST" (spLWTB69H7U) — sexual questions, "is Lacy fat"/looks digs, the
            food prank, Diddy-party question, "who would you leave/dislike" drama and fight questions left out  [CORE]
  onepiece  Fanum "i opened one piece cards for the first time.." (bR0eP0IW-sI)  [AMP]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-14")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-14")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-14")

SPECS = {
    "lie": dict(
        id="core_ranking_core_lie_detector", src_dir=SRC, src="core_lie", out_dir=CORE,
        title=["Ranking {CORE}'s", "Lie Detector Answers"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"Are pigeons spies?\"", emoji="🐦", parts=[(120.1, 124.8), (127.0, 128.7)]),
            dict(slot=5, label="The true king of Arlington", emoji="👑",
                 parts=[(1528.5, 1530.2), (1534.2, 1537.4), (1545.4, 1548.5)]),
            dict(slot=3, label="Marlon = best looking in the universe", emoji="🌌", parts=[(1500.9, 1506.8)]),
            dict(slot=2, label="Fake diamonds? \"Never\"", emoji="💎", parts=[(2540.4, 2543.2), (2545.8, 2553.0)]),
            dict(slot=1, label="All of One Piece on one flight", emoji="✈",
                 parts=[(2319.6, 2325.4), (2337.9, 2343.0), (2344.6, 2351.3)]),
        ],
        fix={"marlin": "MARLON", "neruta": "NARUTO"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
