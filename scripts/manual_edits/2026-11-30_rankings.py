"""Ranking clips 2026-11-30 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  cheats  Agent 00 Gaming "I Tried the BEST Cheat Codes in GTA 6" (7LdXoBl6tvk)                           [AMP]
  fit     Agent 00 "Chat Called Me Fat, So He Helped Me Get Fit" (mLeiKV4MqHg)                            [AMP]
  clips   Agent 00 "Reacting To The Craziest GTA 6 Clips" (IoukQQO4LJE) — only Agent's own commentary      [AMP]
  model   CORE "CORE GUESS THE MODEL" (b60TDR5qWt0, CORE group channel)                                   [CORE]
Not importable: CORE "CORE THANKSGIVING COOK OFF" (329 MB, over the free 299 MB limit).
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-11-30")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-11-30")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-11-30")

SPECS = {
    "cheats": dict(
        id="amp_ranking_agent_cheats", src_dir=SRC, src="agent_cheats", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "GTA 6 Cheat Code Fails"], sub=("(last one ", "😤"),
        moments=[
            dict(slot=4, label="\"Only one active?!\"", emoji="🙄", parts=[(390.7, 396.2)]),
            dict(slot=5, label="No health cheat?!", emoji="❤", parts=[(752.2, 764.2)]),
            dict(slot=3, label="The pinhole cheat", emoji="🌀", parts=[(960.8, 972.3)]),
            dict(slot=2, label="\"Somebody give me keys!\"", emoji="🔑", parts=[(875.0, 887.8)]),
            dict(slot=1, label="\"You're lying, you're lying\"", emoji="😤", parts=[(726.6, 740.4)]),
        ],
        fix={},
    ),
    "fit": dict(
        id="amp_ranking_agent_fit", src_dir=SRC, src="agent_fit", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "30-Day Glow Up"], sub=("(last one ", "💪"),
        moments=[
            dict(slot=4, label="\"Back in my prime: 260.5\"", emoji="⚖", parts=[(95.3, 100.8), (101.0, 105.5)]),
            dict(slot=5, label="Should've stayed in the Amazon", emoji="🌴", parts=[(368.9, 374.3)]),
            dict(slot=3, label="\"I'll throw you in the Amazon\"", emoji="😤", parts=[(404.4, 416.6)]),
            dict(slot=2, label="2,800 calories \"by accident\"", emoji="🍔", parts=[(629.0, 637.2)]),
            dict(slot=1, label="The triceps are coming in", emoji="💪", parts=[(1557.6, 1567.4)]),
        ],
        fix={},
    ),
    "model": dict(
        id="core_ranking_guess_model", src_dir=SRC, src="core_guess_model", out_dir=CORE,
        title=["Ranking {CORE}'s", "Guess The Model Moments"], sub=("(last one ", "😱"),
        moments=[
            dict(slot=4, label="\"You're not a model, bro\"", emoji="🙅", parts=[(1155.3, 1166.1)]),
            dict(slot=5, label="\"What runway?\" City Gear", emoji="👟", parts=[(1346.9, 1358.9)]),
            dict(slot=3, label="Too jolly to be an actor", emoji="😂", parts=[(1478.0, 1487.0)]),
            dict(slot=2, label="\"Six brands?\" Get him out", emoji="🚪", parts=[(3112.2, 3117.5), (3126.4, 3130.3)]),
            dict(slot=1, label="He played Michael Jordan", emoji="😱", parts=[(3241.9, 3247.9), (3258.1, 3266.7), (3271.0, 3275.7)]),
        ],
        fix={"45k": "45K", "45k!": "45K!"},
    ),
    "clips": dict(
        id="amp_ranking_agent_gta_clips", src_dir=SRC, src="agent_gta_clips", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "Craziest GTA 6 Clip Reactions"], sub=("(last one ", "💀"),
        moments=[
            dict(slot=4, label="\"The lesson was your life\"", emoji="💀", parts=[(95.4, 103.1)]),
            dict(slot=5, label="The unluckiest NPC", emoji="🍀", parts=[(179.7, 186.6)]),
            dict(slot=3, label="\"It's supposed to be family friendly\"", emoji="😇", parts=[(344.9, 352.9)]),
            dict(slot=2, label="Lucia has a shower timer?!", emoji="🚿", parts=[(699.8, 702.3), (704.3, 712.4)]),
            dict(slot=1, label="$60 Mandy romance DLC", emoji="💸", parts=[(949.2, 961.1)]),
        ],
        fix={"froxtra": "ROCKSTAR"},
    ),
    "nick": dict(
        id="amp_agent_reacts_nickeh30", src_dir=SRC, src="agent_gta_clips", out_dir=AMP, no_board=True,
        title=["{Agent 00} reacts to", "Nick Eh 30 in GTA 6"], sub=None,
        moments=[dict(slot=1, label="", parts=[(1226.5, 1245.6), (1259.2, 1266.2)])],
        fix={"a30,": "EH 30,", "a30": "EH 30"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
