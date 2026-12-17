"""Ranking clips 2026-12-17 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p). Owner: AMP focus on Kai Cenat; CORE focus on Marlon, Lacy, Stable.
  flight    Lacy "I Almost Died.." (d31eGhNqSSM) — water-fountain story left out                         [CORE]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-17")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-17")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-17")

SPECS = {
    "flight": dict(
        id="core_ranking_lacy_first_flight", src_dir=SRC, src="lacy_died", out_dir=CORE,
        title=["Ranking {Lacy}'s", "Small Plane Moments"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"It's just like a video game\"", emoji="🎮", parts=[(148.3, 150.4), (152.7, 154.5)]),
            dict(slot=5, label="Confidence lasted 2 seconds", emoji="😬", parts=[(156.7, 158.0)]),
            dict(slot=3, label="The weight check got exposed", emoji="⚖", parts=[(179.3, 180.4), (230.6, 232.7), (388.6, 391.0), (401.1, 402.6)]),
            dict(slot=2, label="\"It says no step\"", emoji="🚫", parts=[(408.9, 411.1)]),
            dict(slot=1, label="\"We almost got cooked\"", emoji="🌧", parts=[(764.1, 769.5), (788.9, 791.8), (798.6, 799.6)]),
        ],
        fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
