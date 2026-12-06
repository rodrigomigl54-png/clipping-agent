"""Ranking clips 2026-12-06 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  sneakers  Agent 00 "Sneaker Resellers Are Finally Going Broke.." (bqDV0zm5VMc) — only Agent's commentary [AMP]
  drake     Kai Cenat "Kai Cenat Reacts To The Drake Concert in Fortnite!" (0TGLrGv8yMQ)                    [AMP]
  goodbye   Lacy "Goodbye Marlon." (AwwdJAQ-FzI)                                                            [CORE]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-06")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-06")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-06")

SPECS = {
    "sneakers": dict(
        id="amp_ranking_agent_sneakers", src_dir=SRC, src="agent_sneakers", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "Sneaker Reseller Takes"], sub=("(last one ", "👟"),
        moments=[
            dict(slot=4, label="\"I'm going broke as hell\"", emoji="📉", parts=[(14.3, 18.1)]),
            dict(slot=5, label="\"I genuinely hate Gucci\"", emoji="🙅", parts=[(1863.5, 1871.1)]),
            dict(slot=3, label="A whole room of J's... lost", emoji="👟", parts=[(1257.5, 1262.3)]),
            dict(slot=2, label="The Nike VP's son plug", emoji="🔌", parts=[(1160.0, 1171.1)]),
            dict(slot=1, label="Jeep drivers wave at each other", emoji="🚙", parts=[(2330.1, 2340.7)]),
        ],
        fix={},
    ),
    "goodbye": dict(
        id="core_ranking_marlon_fake_funeral", src_dir=SRC, src="lacy_goodbye", out_dir=CORE,
        title=["Ranking {CORE}'s", "Fake Funeral For Marlon"], sub=("(last one ", "🕊"),
        moments=[
            dict(slot=4, label="How Marlon \"died a hero\"", emoji="🚌", parts=[(85.0, 103.0)]),
            dict(slot=5, label="\"The king passed away\"", emoji="👑", parts=[(156.7, 173.3)]),
            dict(slot=3, label="\"He's in the sky!\"", emoji="☁", parts=[(605.9, 618.5), (638.8, 641.0)]),
            dict(slot=2, label="\"He never stopped filming\"", emoji="🎥", parts=[(1531.4, 1537.9)]),
            dict(slot=1, label="\"The duo of my lifetime\"", emoji="🕊", parts=[(2409.7, 2422.4)]),
        ],
        fix={"marlin": "MARLON", "marlin's": "MARLON'S", "marlin.": "MARLON.", "marlin,": "MARLON,", "arlin's": "MARLON'S"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
