"""Ranking clips 2026-12-16 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  rdj       Kai Cenat "What Happened After Robert Downey Jr Ended My Stream..." (aF5KUTdCEk8) — story only, no
            trailer/movie audio, Cyclops quote + Hemsworth comments left out                              [AMP]
  impostor  Adapt "CORE IMPOSTOR GAME" (ZxSxTtS8uaA) — in-game accusations only                           [CORE]
  plane     Stable Ronaldo "I Tried Flying A Plane!" (MjakwtwzYOM) — swearing on the radio not shown   [CORE]
  uber      Silky "Stuck In An Uber With CORE.." (lKjjU3xxxQ0) — same ride as Adapt's video; jokes about each
            other / the driver and the impostor round already used left out                             [CORE]
  jewel     Agent 00 "These Jewel Thieves Outsmarted Everyone.." (lwBp_joVVwY) — only Agent's own lines; violence,
            arrests and the murder ending left out                                                        [AMP]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-16")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-16")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-16")

SPECS = {
    "rdj": dict(
        id="amp_ranking_kai_avengers_week", src_dir=SRC, src="kai_rdj", out_dir=AMP,
        title=["Ranking {Kai}'s", "Avengers Week Stories"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="Disney put his name on the wall", emoji="📺",
                 parts=[(25.0, 26.5), (40.3, 44.5), (46.8, 48.6)]),
            dict(slot=5, label="\"Almost did a backflip\"", emoji="🤸", parts=[(95.8, 98.5)]),
            dict(slot=3, label="Interview turned into an 8v1", emoji="😰", parts=[(458.8, 465.6)]),
            dict(slot=2, label="RDJ: \"I'm right behind you\"", emoji="🤝", parts=[(888.8, 890.6), (902.0, 904.3)]),
            dict(slot=1, label="\"Where you from, kid?\"", emoji="🕷", parts=[(831.1, 833.0), (852.4, 857.0)]),
        ],
        fix={"rdj": "RDJ"},
    ),
    "impostor": dict(
        id="core_ranking_core_impostor_game", src_dir=SRC, src="core_impostor", out_dir=CORE,
        title=["Ranking {CORE}'s", "Worst Impostor Hints"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"Tattoos\" for a celebrity", emoji="🖋", parts=[(307.5, 313.5), (314.5, 317.4)]),
            dict(slot=5, label="Went niche: \"Minecraft\"", emoji="⛏", parts=[(356.1, 360.0)]),
            dict(slot=3, label="Food hint: \"Fortnite Globals\"", emoji="🍔", parts=[(1109.2, 1112.3), (1186.2, 1187.8), (1190.9, 1194.1)]),
            dict(slot=2, label="\"I ruined the game\"", emoji="🤦", parts=[(973.8, 977.0)]),
            dict(slot=1, label="Voted out the wrong guy", emoji="🎾", parts=[(785.5, 795.0)]),
        ],
        fix={"lazy": "LACY", "lacey": "LACY", "wrecky": "RACKET"},
    ),
    "plane": dict(
        id="core_ranking_stable_flying_plane", src_dir=SRC, src="stable_plane", out_dir=CORE,
        title=["Ranking {Stable}'s", "First Flight Moments"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="Weight check before takeoff", emoji="⚖", parts=[(29.0, 30.9), (32.2, 34.6)]),
            dict(slot=5, label="\"The plane has the parachute\"", emoji="🪂", parts=[(63.5, 66.9), (70.6, 71.4)]),
            dict(slot=3, label="\"What if I press triangle?\"", emoji="🎮", parts=[(546.5, 547.8), (614.6, 619.5)]),
            dict(slot=2, label="Zero gravity was a mistake", emoji="😵", parts=[(698.4, 699.6), (712.8, 714.9), (720.9, 724.4)]),
            dict(slot=1, label="Got a pilot deviation", emoji="📻", parts=[(1337.9, 1343.0), (1385.6, 1389.6), (1371.8, 1373.3)]),
        ],
        fix={"faa": "FAA"},
    ),
    "uber": dict(
        id="core_ranking_silky_uber_ride", src_dir=SRC, src="silky_uber", out_dir=CORE,
        title=["Ranking {Silky}'s", "CORE Car Ride Moments"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="Flight cut short by the FAA", emoji="✈", parts=[(0.0, 5.5)]),
            dict(slot=5, label="\"Flood the chat with L's\"", emoji="📉", parts=[(7.3, 10.2)]),
            dict(slot=3, label="\"Jason, are you my best friend?\"", emoji="🫂", parts=[(15.0, 19.2)]),
            dict(slot=2, label="Fan test: \"Name five songs\"", emoji="🎵", parts=[(1371.8, 1374.5), (1389.5, 1392.7), (1397.3, 1398.0)]),
            dict(slot=1, label="\"You don't like crispy?\"", emoji="🍟", parts=[(1108.1, 1114.0)]),
        ],
        fix={"faa": "FAA", "jean": "JEANS"},
    ),
    "jewel": dict(
        id="amp_ranking_agent_jewel_thieves", src_dir=SRC, src="agent_jewel", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "Jewel Heist Takes"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"Y'all have insurance, bro\"", emoji="🛡", parts=[(300.8, 303.0)]),
            dict(slot=5, label="\"Jewelry is worth nothing\"", emoji="💎", parts=[(260.5, 262.9)]),
            dict(slot=3, label="40-second heist, 5 stars", emoji="⭐", parts=[(598.4, 603.9), (605.0, 605.9)]),
            dict(slot=2, label="\"Glass from Home Depot\"", emoji="🪟", parts=[(821.9, 826.2), (826.8, 830.3)]),
            dict(slot=1, label="\"Bring the necklace to ME\"", emoji="👑", parts=[(520.8, 525.3), (526.1, 528.5)]),
        ],
        fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
