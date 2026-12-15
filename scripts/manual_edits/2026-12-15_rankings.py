"""Ranking clips 2026-12-15 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  snow      Silky "CORE Tries Snowboarding For The FIRST Time.. (bad idea)" (cR7Z7pqPerM)                  [CORE]
  tubing    Marlon "CORE Tried Snow Tubing.." (1ukvHqsT9qE) — lollipop story left out                       [CORE]
  trip      Lacy "This Was The Worst Christmas Trip Ever.." (rlQvHv91P2w)                                     [CORE]
  societies Agent 00 "Craziest Secret Societies That Actually Exist" (HwlU3Nu_ScA) — only Agent's own lines   [AMP]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-15")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-15")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-15")

SPECS = {
    "snow": dict(
        id="core_ranking_silky_snowboarding", src_dir=SRC, src="silky_snow", out_dir=CORE,
        title=["Ranking {Silky}'s", "First Time Snowboarding"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"Falling every 10 seconds\"", emoji="⏱", parts=[(499.8, 502.3), (503.4, 506.4)]),
            dict(slot=5, label="\"I think I broke the phone\"", emoji="📱", parts=[(143.1, 147.1)]),
            dict(slot=3, label="\"You're gonna take out a kid\"", emoji="👶", parts=[(1121.0, 1123.7)]),
            dict(slot=2, label="Motivational speech mid-fall", emoji="🎤", parts=[(364.1, 372.9), (387.2, 394.6)]),
            dict(slot=1, label="Made it down after 1.5 hours", emoji="🏂",
                 parts=[(1198.9, 1200.4), (1227.6, 1228.8), (1230.3, 1231.4)]),
        ],
        fix={},
    ),
    "tubing": dict(
        id="core_ranking_core_snow_tubing", src_dir=SRC, src="marlon_tube", out_dir=CORE,
        title=["Ranking {CORE}'s", "Snow Tubing Moments"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"I feel like a child again\"", emoji="🧒", parts=[(314.9, 319.4)]),
            dict(slot=5, label="\"I thought we were dead\"", emoji="💀", parts=[(47.8, 53.0), (88.7, 93.1)]),
            dict(slot=3, label="Crashed at the finish line", emoji="💥", parts=[(157.9, 167.6)]),
            dict(slot=2, label="Running it with one hand", emoji="🤳", parts=[(611.5, 618.0), (628.4, 631.0), (664.9, 667.0)]),
            dict(slot=1, label="Fun day... minus 2 concussions", emoji="🤕", parts=[(717.6, 719.2), (722.2, 726.0)]),
        ],
        fix={"lays": "LACY"},
    ),
    "trip": dict(
        id="core_ranking_lacy_snow_trip", src_dir=SRC, src="lacy_trip", out_dir=CORE,
        title=["Ranking {Lacy}'s", "Snow Trip Fails"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="Dressed as a blueberry", emoji="🫐", parts=[(134.3, 137.6), (139.2, 139.9), (1000.8, 1001.7)]),
            dict(slot=5, label="No board, \"going for the views\"", emoji="🏔", parts=[(225.6, 229.2), (232.3, 235.1)]),
            dict(slot=3, label="Ski lift too fast", emoji="🚡", parts=[(246.7, 252.7), (262.7, 265.2)]),
            dict(slot=2, label="Banned from going back up", emoji="⛔", parts=[(434.8, 441.6)]),
            dict(slot=1, label="First steak: raw, then burnt", emoji="🥩", parts=[(483.6, 486.6), (764.3, 767.4)]),
        ],
        fix={"salkey": "SILKY", "chad": "CHAT"},
    ),
    "societies": dict(
        id="amp_ranking_agent_secret_societies", src_dir=SRC, src="agent_soc", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "Secret Society Takes"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"Why are they in diapers?\"", emoji="🧷", parts=[(183.1, 187.4)]),
            dict(slot=5, label="Thought it was the G8 summit", emoji="🌍", parts=[(218.2, 226.5)]),
            dict(slot=3, label="\"Stop trying to scare me!\"", emoji="😨", parts=[(240.9, 247.8)]),
            dict(slot=2, label="\"Just break in there, bro\"", emoji="💀", parts=[(1172.7, 1175.4), (1178.0, 1181.4)]),
            dict(slot=1, label="The Kyle Lowry urinal story", emoji="🚽", parts=[(136.4, 143.2)]),
        ],
        fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
