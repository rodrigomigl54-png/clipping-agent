"""Ranking clips 2026-12-01 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  cuban   Marlon "CUBAN MUKBANG WITH CORE!" (4cbrHT2ieZE) — Marlon + CORE at the table               [CORE]
  marlon  Marlon "The GTA 6 Ending Broke Me.." (u_18P45v0ew)                                          [CORE]
  driver  Agent 00 Gaming "Proving I'm The Best Driver in GTA 6" (xouUBdEJ-1M)                        [AMP]
Not importable: Duke Dennis "GTA 6 Walkthrough PT 4" (age-restricted on YouTube).
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-01")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-01")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-01")

SPECS = {
    "cuban": dict(
        id="core_ranking_cuban_mukbang", src_dir=SRC, src="marlon_cuban", out_dir=CORE,
        title=["Ranking {CORE}'s", "Cuban Mukbang Moments"], sub=("(last one ", "👑"),
        moments=[
            dict(slot=4, label="\"What is Cuban food?\"", emoji="🇨🇺", parts=[(1227.6, 1242.3)]),
            dict(slot=5, label="Not in the group chat", emoji="📱", parts=[(724.6, 737.8)]),
            dict(slot=3, label="Who's furthest in GTA 6?", emoji="🎮", parts=[(2696.0, 2709.4)]),
            dict(slot=2, label="\"Best I've ever been\"", emoji="🏆", parts=[(1393.1, 1405.4)]),
            dict(slot=1, label="Sweden's king breaks laws?", emoji="👑", parts=[(2796.5, 2809.0)]),
        ],
        fix={"marlin.": "MARLON.", "marlin": "MARLON"},
    ),
    "marlon": dict(
        id="core_ranking_marlon_gta_ending", src_dir=SRC, src="marlon_gta", out_dir=CORE,
        title=["Ranking {Marlon}'s", "GTA 6 Ending Reactions"], sub=("(last one ", "💔"),
        moments=[
            dict(slot=4, label="Paid $220K for nothing", emoji="💸", parts=[(1028.3, 1033.0)]),
            dict(slot=5, label="\"Bonnie and Clyde\" jailbreak", emoji="🚔", parts=[(1319.3, 1325.1)]),
            dict(slot=3, label="\"Fast and Furious!\"", emoji="🏎", parts=[(2085.6, 2090.0), (2097.3, 2103.1)]),
            dict(slot=2, label="\"We got the same ending\"", emoji="🤝", parts=[(2549.0, 2559.3)]),
            dict(slot=1, label="\"I'll never play this again\"", emoji="💔", parts=[(2713.1, 2726.1)]),
        ],
        fix={"marty": "MARTY"},
    ),
    "driver": dict(
        id="amp_ranking_agent_driver", src_dir=SRC, src="agent_driver", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "\"Best Driver In GTA 6\" Run"], sub=("(last one ", "🏁"),
        moments=[
            dict(slot=4, label="\"It's about the driver\"", emoji="🧠", parts=[(390.6, 404.2)]),
            dict(slot=5, label="Crashes = reading chat", emoji="💬", parts=[(548.2, 560.2)]),
            dict(slot=3, label="Shot at mid-race", emoji="🔫", parts=[(1157.5, 1170.6)]),
            dict(slot=2, label="\"I'm in a James Bond movie\"", emoji="🕶", parts=[(2584.2, 2597.8)]),
            dict(slot=1, label="\"I've graduated, chat\"", emoji="🏁", parts=[(3113.7, 3128.7)]),
        ],
        fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
