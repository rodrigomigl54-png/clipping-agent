"""Ranking clips 2026-12-05 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  room    Lacy "I Gave Marlon's Room a Christmas Makeover.." (DaNIwHPIaB0)                            [CORE]
  vegas   Stable Ronaldo "I Moved To Vegas With Jynxzi, Joe Bartolozzi & Los!" (91fkibRcxVA)          [CORE]
  cars    Agent 00 "America Is NOT Ready for Chinese Cars.." (BoplTpO8PXA)                            [AMP]
Skipped: Agent 00 "The Dark Web Is Worse Than I Thought.." (cJNLNm1e9WI) — covers a child-abuse site case.
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-05")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-05")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-05")

SPECS = {
    "room": dict(
        id="core_ranking_lacy_marlon_room", src_dir=SRC, src="lacy_room", out_dir=CORE,
        title=["Ranking {Lacy}'s", "Christmas Surprise For Marlon"], sub=("(last one ", "🎄"),
        moments=[
            dict(slot=4, label="Marlon's text: \"hold you\"", emoji="📱", parts=[(137.2, 147.5)]),
            dict(slot=5, label="Didn't he do this last year?", emoji="🤔", parts=[(1070.9, 1083.2)]),
            dict(slot=3, label="A tree stand on wood floors", emoji="🌲", parts=[(1465.9, 1474.9)]),
            dict(slot=2, label="Pink roses: \"for you\"", emoji="🌹", parts=[(2158.3, 2167.1)]),
            dict(slot=1, label="The final room reveal", emoji="🎄", parts=[(2285.7, 2302.3)]),
        ],
        fix={"marlin": "MARLON", "marlin's": "MARLON'S", "marlin.": "MARLON."},
    ),
    "cars": dict(
        id="amp_ranking_agent_chinese_cars", src_dir=SRC, src="agent_cars", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "Chinese Car Reactions"], sub=("(last one ", "🚗"),
        moments=[
            dict(slot=4, label="\"We finna smuggle this in\"", emoji="📦", parts=[(451.4, 455.4)]),
            dict(slot=5, label="Program it to be your servant", emoji="🤖", parts=[(663.1, 669.3)]),
            dict(slot=3, label="A car with pet mode?!", emoji="🐶", parts=[(1438.8, 1440.9), (1450.1, 1451.8)]),
            dict(slot=2, label="\"Tell me the downside\"", emoji="🤨", parts=[(1175.5, 1188.3)]),
            dict(slot=1, label="\"I will fly to China\"", emoji="✈", parts=[(2166.6, 2172.3), (2188.1, 2193.0)]),
        ],
        fix={"bong,": "BAUM,", "bong": "BAUM"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
