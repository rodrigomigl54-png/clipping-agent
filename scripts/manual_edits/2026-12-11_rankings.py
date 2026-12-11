"""Ranking clips 2026-12-11 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  cfa       Stable "I Tried Every Item From Chick-Fil-A!" (aB8gVm6EsTA) with Lacy — "fat people"/"pedo"/church jokes left out  [CORE]
  gadgets   Kai "Trying Avengers Gadgets In Real Life!" (iD-PTIrZeXI) — prop maker's working props, no trailer footage  [AMP]
  room      Kai "Revealing My Custom Built Avengers Room!" (c_stYCfxF9Q) — Russo video message left out (Marvel footage)  [AMP]
  bball     Marlon "I Played Basketball With CORE.." (7StszhG7Vik) — slur at 14:58 and insult-heavy trash talk left out  [CORE]
  skipped   Fanum "rakai is officially a lamb bro.." (psF4pveajSI) — vidIQ free import failed (download refused)
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-11")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-11")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-11")

SPECS = {
    "cfa": dict(
        id="core_ranking_stable_lacy_chick_fil_a", src_dir=SRC, src="stable_cfa", out_dir=CORE,
        title=["Ranking {Stable & Lacy}'s", "Chick-fil-A Moments"], sub=("(last one ", "🐔"),
        moments=[
            dict(slot=4, label="Arby's menu = hospital", emoji="🏥", parts=[(194.9, 204.7)]),
            dict(slot=5, label="\"I could eat 182 of these\"", emoji="🍗", parts=[(388.1, 393.3)]),
            dict(slot=3, label="BBQ sauce = worst sauce ever", emoji="🤢", parts=[(1306.4, 1311.8), (1326.2, 1335.3)]),
            dict(slot=2, label="Hates birthday cake", emoji="🎂", parts=[(691.0, 695.3), (715.4, 718.4)]),
            dict(slot=1, label="Drank 10 sauce cups", emoji="🥤", parts=[(1206.8, 1215.1)]),
        ],
        fix={"rvs": "ARBY'S", "garlic": "GARBAGE", "early": "CURLY", "wear": "KNOW,"},
    ),
    "gadgets": dict(
        id="amp_ranking_kai_avengers_gadgets", src_dir=SRC, src="kai_gadgets", out_dir=AMP,
        title=["Ranking {Kai}'s", "Avengers Gadget Moments"], sub=("(last one ", "🔨"),
        moments=[
            dict(slot=4, label="Real Magneto glove", emoji="🧲", parts=[(591.4, 598.4)]),
            dict(slot=5, label="\"You don't save anybody, but I try\"", emoji="🦸", parts=[(25.2, 32.6)]),
            dict(slot=3, label="80,000-volt Shocker gauntlet", emoji="⚡", parts=[(350.0, 361.5)]),
            dict(slot=2, label="First person ever to try it", emoji="🥇", parts=[(161.8, 173.7)]),
            dict(slot=1, label="Not worthy of Thor's hammer", emoji="🔨", parts=[(69.2, 74.0), (80.0, 81.6), (84.2, 90.6)]),
        ],
        fix={"gunwalker": "WINTER SOLDIER"},
    ),
    "room": dict(
        id="amp_ranking_kai_avengers_room", src_dir=SRC, src="kai_room", out_dir=AMP,
        title=["Ranking {Kai}'s", "Avengers Room Moments"], sub=("(last one ", "🫶"),
        moments=[
            dict(slot=4, label="\"Nobody in the world knows\"", emoji="🤫", parts=[(405.0, 412.3)]),
            dict(slot=5, label="Real Thor's hammer from 2011", emoji="🔨", parts=[(134.8, 142.7)]),
            dict(slot=3, label="They brought the Tesseract", emoji="💎", parts=[(293.2, 305.6)]),
            dict(slot=2, label="The Avengers are coming", emoji="🛡", parts=[(494.6, 504.6)]),
            dict(slot=1, label="Mom: \"Greater than great\"", emoji="🫶", parts=[(676.0, 690.0)]),
        ],
        fix={},
    ),
    "bball": dict(
        id="core_ranking_marlon_core_basketball", src_dir=SRC, src="marlon_bball", out_dir=CORE,
        title=["Ranking {Marlon & CORE}'s", "Basketball Moments"], sub=("(last one ", "🏀"),
        moments=[
            dict(slot=4, label="\"Seven in a row\"", emoji="🔥", parts=[(243.0, 251.6)]),
            dict(slot=5, label="\"There's a magnet in the ball\"", emoji="🧲", parts=[(806.1, 809.0), (813.2, 815.2)]),
            dict(slot=3, label="\"King can't foul\"", emoji="👑", parts=[(852.3, 861.7)]),
            dict(slot=2, label="\"Y'all are jesters\"", emoji="🃏", parts=[(776.4, 780.1), (786.4, 790.4)]),
            dict(slot=1, label="Next shot wins", emoji="🏆", parts=[(1632.2, 1635.1), (1637.7, 1646.4)]),
        ],
        fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
