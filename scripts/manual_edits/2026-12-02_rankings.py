"""Ranking clips 2026-12-02 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  suit    Kai Cenat "Is a $20,000 War Machine Suit Worth It?" (ef-5VuqfDnM)                         [AMP]
  ai      Kai Cenat "I Talked To The Scariest AI Bot... (Emma AI)" (EKADHM5EJjU)                     [AMP]
  china   Agent 00 "I Can't Believe This Exists in China.." (WTg1vy_ZREQ) — only Agent's commentary [AMP]
  house   Stable Ronaldo "I Decorated Our $20,000,000 House!" (K_5pvEtQKoQ)                         [CORE]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-02")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-02")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-02")

SPECS = {
    "suit": dict(
        id="amp_ranking_kai_war_machine", src_dir=SRC, src="kai_suit", out_dir=AMP,
        title=["Ranking {Kai Cenat}'s", "$20,000 War Machine Suit"], sub=("(last one ", "🤖"),
        moments=[
            dict(slot=4, label="It came in 3 crates", emoji="📦", parts=[(13.2, 27.4)]),
            dict(slot=5, label="\"I think it actually shoots\"", emoji="🔫", parts=[(268.3, 272.5)]),
            dict(slot=3, label="\"I just got scammed\"", emoji="😭", parts=[(426.4, 431.8), (445.2, 454.4)]),
            dict(slot=2, label="The hand was in the leg", emoji="🦾", parts=[(743.5, 750.7), (752.5, 756.5)]),
            dict(slot=1, label="\"Hey Jarvis, open mask!\"", emoji="🤖", parts=[(836.2, 840.8), (842.4, 845.1), (850.4, 860.0)]),
        ],
        fix={"proto": "PROTO"},
    ),
    "ai": dict(
        id="amp_ranking_kai_emma_ai", src_dir=SRC, src="kai_ai", out_dir=AMP,
        title=["Ranking {Kai Cenat} vs", "The Scariest AI Bot"], sub=("(last one ", "😭"),
        moments=[
            dict(slot=4, label="She knows his hoodie color", emoji="👀", parts=[(307.0, 313.0), (317.7, 318.5)]),
            dict(slot=5, label="\"You hacked my database\"", emoji="💻", parts=[(340.6, 347.5)]),
            dict(slot=3, label="She guessed the basement", emoji="🏠", parts=[(412.9, 419.5), (444.4, 447.1)]),
            dict(slot=2, label="\"No, you demon!\"", emoji="😈", parts=[(763.9, 773.0)]),
            dict(slot=1, label="Starting AI drama", emoji="😭", parts=[(985.5, 997.3), (1002.3, 1004.2)]),
        ],
        fix={"sanat": "CENAT", "sanat,": "CENAT,"},
    ),
    "house": dict(
        id="core_ranking_stable_house", src_dir=SRC, src="stable_house", out_dir=CORE,
        title=["Ranking {Stable Ronaldo}'s", "$20M CORE House Makeover"], sub=("(last one ", "🎄"),
        moments=[
            dict(slot=4, label="Can't fold the car seats", emoji="🚗", parts=[(223.1, 234.3)]),
            dict(slot=5, label="\"Mid mid mid mid\"", emoji="🍭", parts=[(540.6, 547.0)]),
            dict(slot=3, label="Taller than him", emoji="🦌", parts=[(578.5, 593.5)]),
            dict(slot=2, label="\"I'm a grown man\"", emoji="💪", parts=[(878.7, 885.3)]),
            dict(slot=1, label="\"I didn't really do this\"", emoji="🎄", parts=[(1041.8, 1054.7)]),
        ],
        fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
