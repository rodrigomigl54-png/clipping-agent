"""Ranking clips 2026-12-13 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  omegle    Stable "I Went On Omegle.." / Omi TV (Me3f-DUrk1E) — minors (kid with 15-y/o brother, 16-y/o), sexual
            talk, vaping-in-bed couple, pregnancy story, slur at 8:48, drugs/autism bit, witchcraft/family story,
            "kicked out of core" bit and the "Indian" line all left out  [CORE]
  avengers  Kai Cenat "The Avengers Come On Kai Cenat's Stream!" (o7RZhs3tSPo)  [AMP]
  skipped   CORE "GUESS THE MODEL" (b60TDR5qWt0) — vidIQ free import failed (55 min)
  skipped   Fanum Corvette vs police (B9_AxPHglNg) — real police chase, not attempted
  skipped   Fanum "rakai is officially a lamb bro.." (psF4pveajSI) — import failed twice (12.12)
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-13")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-13")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-13")

SPECS = {
    "omegle": dict(
        id="core_ranking_stable_omegle", src_dir=SRC, src="stable_omegle", out_dir=CORE,
        title=["Ranking {Stable}'s", "Omegle Moments"], sub=("(last one ", "📹"),
        moments=[
            dict(slot=4, label="Meets a GTA 6 fan", emoji="🎮", parts=[(874.2, 876.0), (879.2, 885.7)]),
            dict(slot=5, label="\"Am I chopped?\"", emoji="😭", parts=[(81.1, 85.5), (623.0, 625.7), (633.3, 636.3)]),
            dict(slot=3, label="\"You kinda look like Nettspend\"", emoji="👀",
                 parts=[(1196.6, 1201.0), (1202.3, 1206.2), (1208.1, 1210.3)]),
            dict(slot=2, label="Flexes his FNCS win", emoji="🏆", parts=[(1179.1, 1185.4), (1189.9, 1192.7)]),
            dict(slot=1, label="\"You're lying\"", emoji="🤥", parts=[(410.9, 415.3), (424.3, 428.6), (432.0, 435.3)]),
        ],
        fix={"net": "NETT"},
    ),
    "avengers": dict(
        id="amp_ranking_kai_avengers_stream", src_dir=SRC, src="kai_avengers", out_dir=AMP,
        title=["Ranking {Kai Cenat}'s", "Avengers Stream Moments"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"I could feel the aura\"", emoji="😮", parts=[(403.0, 404.8), (407.4, 412.6)]),
            dict(slot=5, label="Explains what \"chat\" is", emoji="💬", parts=[(502.4, 505.2), (515.0, 518.0)]),
            dict(slot=3, label="Two and a half Captain Americas", emoji="🛡", parts=[(2285.3, 2292.2)]),
            dict(slot=2, label="Asks to be in the movie", emoji="🎬",
                 parts=[(1299.8, 1302.2), (1308.3, 1309.5), (1312.3, 1316.9)]),
            dict(slot=1, label="Gets the last Doomsday hat", emoji="🎩",
                 parts=[(325.0, 327.1), (335.0, 342.5), (346.0, 348.6)]),
        ],
        fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
