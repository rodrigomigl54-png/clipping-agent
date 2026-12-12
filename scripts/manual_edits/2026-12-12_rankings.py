"""Ranking clips 2026-12-12 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  aigf      Stable "Meeting My AI Girlfriend.." (6Tns3qOuD9Y) — sexual questions, weight/looks, constipation story,
            "gay edits" and sad "proud of me" parts left out  [CORE]
  consp2    Agent 00 "Conspiracy Theorists Were Right AGAIN.." (9AlrK9vevvY) — only Agent's own commentary (no narrator /
            VW footage); slurs at 0:57, 1:57, 33:11 left out  [AMP]
  skipped   Silky "SHORT STREAM" (PXd7JxXUTxY) — same basketball game as 2026-12-11 bball + many slurs
  skipped   Fanum "rakai is officially a lamb bro.." (psF4pveajSI) — vidIQ free import failed twice
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-12")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-12")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-12")

SPECS = {
    "aigf": dict(
        id="core_ranking_stable_vs_ai_girlfriend", src_dir=SRC, src="stable_aigf", out_dir=CORE,
        title=["Ranking {Stable}'s", "AI Girlfriend Moments"], sub=("(last one ", "🤖"),
        moments=[
            dict(slot=4, label="\"Hunger eyes, definitely\"", emoji="👀", parts=[(578.7, 586.8)]),
            dict(slot=5, label="The gym chase story", emoji="🏃", parts=[(75.5, 79.9), (104.4, 108.2)]),
            dict(slot=3, label="Lambo = \"fun bonfire\"", emoji="🔥", parts=[(835.1, 840.6)]),
            dict(slot=2, label="Marlon is \"the CEO\"", emoji="👑", parts=[(1200.3, 1209.8), (1210.7, 1212.7)]),
            dict(slot=1, label="She hung up on him", emoji="📵", parts=[(641.4, 647.3), (657.4, 664.1)]),
        ],
        fix={"marlin": "MARLON", "enter": "END THIS"},
    ),
    "consp2": dict(
        id="amp_ranking_agent_conspiracy_takes_2", src_dir=SRC, src="agent_consp2", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "Conspiracy Takes Pt. 2"], sub=("(last one ", "🕵"),
        moments=[
            dict(slot=4, label="Puts on his \"little top hat\"", emoji="🎩", parts=[(2077.1, 2081.7)]),
            dict(slot=5, label="CIA mind-reading tryouts", emoji="🔮", parts=[(106.6, 114.3)]),
            dict(slot=3, label="\"You're a rock guy\"", emoji="🪨", parts=[(1995.7, 2002.4)]),
            dict(slot=2, label="His own car fails the test", emoji="🚗", parts=[(1120.8, 1130.9), (1133.3, 1136.1)]),
            dict(slot=1, label="\"Mafia? My mind goes to Kai\"", emoji="🎰", parts=[(922.7, 926.9)]),
        ],
        fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
