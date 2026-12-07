"""Ranking clips 2026-12-07 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  pets      Stable Ronaldo "Seafood Boil Mukbang" (M3iOOlXDktY) — only the pet stories (edibles/sex talk skipped) [CORE]
  conspiracy Agent 00 "These Conspiracy Theories Were Actually True.." (UTOQe_CnpJ4) — only Agent's commentary [AMP]
  (skipped) Agent 00 "Hunting Down Atlanta's Most Wanted Criminals" (QpdRWzfWpL8) — real arrests/suspects/meth
  game21    Silky "CORE GAME OF 21!" (menzohFoKDM)                                                           [CORE]
  cars      Lacy "how I bought 4 cars in a year.." (AGVSAR99P7A)                                             [CORE]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-07")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-07")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-07")

SPECS = {
    "pets": dict(
        id="core_ranking_stable_pet_stories", src_dir=SRC, src="stable_seafood", out_dir=CORE,
        title=["Ranking {CORE}'s", "Craziest Pet Stories"], sub=("(last one ", "🦎"),
        moments=[
            dict(slot=4, label="\"They're in the lake... living\"", emoji="🐢", parts=[(238.5, 246.1)]),
            dict(slot=5, label="Dogs that lived to 18", emoji="🐶", parts=[(311.0, 320.5)]),
            dict(slot=3, label="The guinea pig got sat on", emoji="🐹", parts=[(161.9, 166.4), (173.7, 178.5)]),
            dict(slot=2, label="The fish that kept escaping", emoji="🐟", parts=[(251.1, 263.5)]),
            dict(slot=1, label="Banned from owning Komodo dragons", emoji="🦎", parts=[(420.7, 431.8)]),
        ],
        fix={"los": "LOS", "los.": "LOS.", "los,": "LOS,"},
    ),
    "cars": dict(
        id="core_ranking_lacy_fourth_car", src_dir=SRC, src="lacy_cars", out_dir=CORE,
        title=["Ranking {Lacy}'s", "4th Car Pickup Moments"], sub=("(last one ", "🚗"),
        moments=[
            dict(slot=4, label="\"I have a family car now\"", emoji="👨‍👩‍👦", parts=[(476.0, 486.3)]),
            dict(slot=5, label="\"BMW, please sponsor me\"", emoji="🙏", parts=[(438.0, 447.3)]),
            dict(slot=3, label="Coco vs the white seats", emoji="🐶", parts=[(805.0, 817.3)]),
            dict(slot=2, label="\"Better drive than a Urus\"", emoji="🏎", parts=[(365.0, 374.6)]),
            dict(slot=1, label="How trolling Clix made him a streamer", emoji="🎮", parts=[(1019.0, 1032.3), (1044.0, 1049.6)]),
        ],
        fix={"clicks": "CLIX", "clicks.": "CLIX.", "clicks,": "CLIX,", "lacey": "LACY", "lacey,": "LACY,"},
    ),
    "game21": dict(
        id="core_ranking_game_of_21", src_dir=SRC, src="silky_21", out_dir=CORE,
        title=["Ranking {CORE}'s", "Game Of 21 Moments"], sub=("(last one ", "🏀"),
        moments=[
            dict(slot=4, label="Refused to win off a free throw", emoji="🙅", parts=[(981.4, 993.5)]),
            dict(slot=5, label="\"Ready for winter sports\"", emoji="🥶", parts=[(12.3, 20.6)]),
            dict(slot=3, label="Shooting over his head", emoji="🎯", parts=[(1855.6, 1869.6)]),
            dict(slot=2, label="Ran straight into the camera", emoji="🎥", parts=[(2359.1, 2370.0), (2377.6, 2381.0)]),
            dict(slot=1, label="\"I took back what's mine\"", emoji="🏆", parts=[(2431.8, 2443.8)]),
        ],
        fix={},
    ),
    "conspiracy": dict(
        id="amp_ranking_agent_conspiracy_takes", src_dir=SRC, src="agent_conspiracy", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "Conspiracy Theory Takes"], sub=("(last one ", "🕵"),
        moments=[
            dict(slot=4, label="\"Who said birds aren't real?\"", emoji="🐦", parts=[(23.9, 33.3)]),
            dict(slot=5, label="\"Everything I eat is zero sugar\"", emoji="🥤", parts=[(960.8, 968.6)]),
            dict(slot=3, label="Cats are too selfish to be spies", emoji="🐈", parts=[(137.7, 150.7)]),
            dict(slot=2, label="\"We should stand with the ravens\"", emoji="🐦‍⬛", parts=[(56.0, 60.9), (68.0, 72.2), (77.7, 84.6)]),
            dict(slot=1, label="\"They're not missing, they're just dead\"", emoji="💀", parts=[(1252.6, 1256.6), (1265.6, 1271.5)]),
        ],
        fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
