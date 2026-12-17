"""Ranking clips 2026-12-17 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p). Owner: AMP focus on Kai Cenat; CORE focus on Marlon, Lacy, Stable.
  flight    Lacy "I Almost Died.." (d31eGhNqSSM) — water-fountain story left out                         [CORE]
  trivia    Marlon "I Tried Krillion for the First Time!" (dAlq56kx7vE) — wine question and dark joke left out [CORE]
  bday      Kai Cenat "My Most Expensive Birthday Ever..." (4SxMPdF_Cc8) — only the gifts; sister's car and
            slurs left out                                                                                 [AMP]
  magic     Kai Cenat "I Met The Craziest Magician On Monkey..." (11r8Q5ObCSQ) — only the (adult) magician's
            tricks; other strangers left out                                                              [AMP]
  feud      Marlon "CORE FAMILY FEUD!" (XtRpqBRsGRM) — CORE vs 5 strangers; sexual/drinking answers, swearing left out [CORE]
  cars      Stable Ronaldo "Touring The #1 Car Collection In America!" (Dwx2uaBRlUQ) — 2nd import try worked  [CORE]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-17")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-17")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-17")

SPECS = {
    "flight": dict(
        id="core_ranking_lacy_first_flight", src_dir=SRC, src="lacy_died", out_dir=CORE,
        title=["Ranking {Lacy}'s", "Small Plane Moments"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"It's just like a video game\"", emoji="🎮", parts=[(148.3, 150.4), (152.7, 154.5)]),
            dict(slot=5, label="Confidence lasted 2 seconds", emoji="😬", parts=[(156.7, 158.0)]),
            dict(slot=3, label="The weight check got exposed", emoji="⚖", parts=[(179.3, 180.4), (230.6, 232.7), (388.6, 391.0), (401.1, 402.6)]),
            dict(slot=2, label="\"It says no step\"", emoji="🚫", parts=[(408.9, 411.1)]),
            dict(slot=1, label="\"We almost got cooked\"", emoji="🌧", parts=[(764.1, 769.5), (788.9, 791.8), (798.6, 799.6)]),
        ],
        fix={},
    ),
    "trivia": dict(
        id="core_ranking_marlon_trivia", src_dir=SRC, src="marlon_krillion", out_dir=CORE,
        title=["Ranking {Marlon}'s", "Worst Trivia Answers"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"Best score in the house\"", emoji="🧠", parts=[(19.4, 22.0), (37.3, 38.7)]),
            dict(slot=5, label="Didn't know what a vowel is", emoji="🔤", parts=[(67.6, 69.6), (71.0, 72.4), (80.1, 81.0), (92.7, 93.7)]),
            dict(slot=3, label="Round with a hole: weight plate", emoji="🏋", parts=[(103.3, 105.9), (110.0, 110.6)]),
            dict(slot=2, label="Forgot the word orangutan", emoji="🦧", parts=[(320.4, 321.7), (326.9, 328.1), (331.8, 333.2)]),
            dict(slot=1, label="Coastline? \"Costa Rica\"", emoji="🏖", parts=[(497.6, 499.0), (504.1, 505.0), (510.4, 511.8), (481.6, 483.5)]),
        ],
        fix={},
    ),
    "bday": dict(
        id="amp_ranking_kai_birthday_gifts", src_dir=SRC, src="kai_bday", out_dir=AMP,
        title=["Ranking {Kai}'s", "Birthday Gifts"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="Picked from 500 watches", emoji="⌚", parts=[(680.3, 684.3), (692.1, 694.1)]),
            dict(slot=5, label="Guess the price, keep the watch", emoji="🎯", parts=[(982.4, 988.3)]),
            dict(slot=3, label="MJ's handwritten lyrics", emoji="📝", parts=[(551.5, 556.3), (557.5, 560.1), (574.5, 575.4)]),
            dict(slot=2, label="\"I might be cooked\"", emoji="😰", parts=[(1163.5, 1170.2)]),
            dict(slot=1, label="Missed the $880K watch", emoji="💸", parts=[(1212.9, 1217.2), (1226.7, 1233.4), (1246.1, 1247.0)]),
        ],
        fix={},
    ),
    "magic": dict(
        id="amp_ranking_kai_magician", src_dir=SRC, src="kai_magic", out_dir=AMP,
        title=["Ranking {Kai} vs", "The Monkey App Magician"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"Two random numbers\"", emoji="🔢", parts=[(1594.7, 1596.4), (1609.9, 1611.5)]),
            dict(slot=5, label="Numbers already on the card", emoji="🃏", parts=[(1621.6, 1625.4)]),
            dict(slot=3, label="Kai exposed the trick", emoji="🕵", parts=[(1626.8, 1633.8)]),
            dict(slot=2, label="Round 2: \"You got me\"", emoji="🫡", parts=[(1644.8, 1647.2), (1649.9, 1650.3), (1653.2, 1654.2)]),
            dict(slot=1, label="The jump scare", emoji="😱", parts=[(1700.0, 1702.7), (1715.3, 1724.5), (1731.0, 1734.1), (1741.5, 1744.4)]),
        ],
        fix={},
    ),
    "feud": dict(
        id="core_ranking_core_family_feud", src_dir=SRC, src="marlon_feud", out_dir=CORE,
        title=["Ranking {CORE}'s", "Family Feud Answers"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="Milk & cookies? Incorrect", emoji="🍪", parts=[(1019.4, 1022.6), (1027.2, 1028.0), (1031.8, 1032.8)]),
            dict(slot=5, label="Jason: \"The Three Stooges?\"", emoji="🤡", parts=[(1631.2, 1631.8), (1636.9, 1638.4)]),
            dict(slot=3, label="Lacy skipped the easy one", emoji="❄", parts=[(1656.5, 1657.8), (1660.6, 1661.5)]),
            dict(slot=2, label="Marlon: Frosty the Snowman", emoji="⛄", parts=[(1682.5, 1683.1), (1685.0, 1687.0), (1688.2, 1690.3)]),
            dict(slot=1, label="Triple points... CORE wins", emoji="🏆", parts=[(2198.0, 2199.3), (2304.2, 2308.3)]),
        ],
        fix={"students": "STOOGES", "kor": "CORE", "marlin": "MARLON"},
    ),
    "cars": dict(
        id="core_ranking_stable_car_collection", src_dir=SRC, src="stable_cars", out_dir=CORE,
        title=["Ranking {Stable}'s", "Car Collection Tour"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"$10M budget, what do you buy?\"", emoji="💰", parts=[(751.1, 756.3)]),
            dict(slot=5, label="\"What are we doing wrong?\"", emoji="📉", parts=[(788.7, 793.4), (793.7, 794.9)]),
            dict(slot=3, label="The crashed F40's wheel", emoji="🛞", parts=[(1762.8, 1768.1)]),
            dict(slot=2, label="\"It's an alien\"", emoji="👽", parts=[(1878.0, 1878.5), (1881.5, 1886.9)]),
            dict(slot=1, label="Hypercar ride + GTA 6 talk", emoji="🏎", parts=[(2584.2, 2586.1), (2587.9, 2589.2), (2601.2, 2602.0), (2604.4, 2606.5)]),
        ],
        fix={"gt6": "GTA 6", "f40": "F40", "gtr": "GTR"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
