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
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
