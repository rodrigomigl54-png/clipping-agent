"""18.12 ranking clips (private test, third-party footage).

xmas   - Kai Cenat "Christmas With AMP" (Cr21bwsfvYg), AMP 7 Days of Christmas BTS
bball  - Marlon "CORE BASKETBALL TOURNAMENT PRACTICE!" (nXQl6ziR2jk)
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)

SRC = str(ROOT / "assets/streams/2026-12-18")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-18")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-18")

SPECS = {
    "xmas": dict(
        id="amp_ranking_amp_christmas_bts", src_dir=SRC, src="kai_xmas", out_dir=AMP,
        title=["Ranking {AMP}'s", "Christmas Shoot BTS"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="A real raccoon on set", emoji="🦝", parts=[(76.5, 80.3), (89.5, 92.1)]),
            dict(slot=5, label="\"Never wore rompers in my life\"", emoji="🎄", parts=[(45.4, 50.3)]),
            dict(slot=3, label="Fanum stuck in the chimney", emoji="🎆", parts=[(403.0, 405.0), (408.1, 409.9), (475.6, 477.4)]),
            dict(slot=2, label="It actually snowed in Atlanta", emoji="❄", parts=[(511.4, 516.0), (517.1, 523.2)]),
            dict(slot=1, label="Roasting Chris, take after take", emoji="🫏", parts=[(620.5, 628.4), (640.5, 641.2), (644.6, 648.5), (665.7, 668.0)]),
        ],
        fix={"fandom": "FANUM"},
    ),
    "bball": dict(
        id="core_ranking_marlon_basketball_practice", src_dir=SRC, src="marlon_bball", out_dir=CORE,
        title=["Ranking {Marlon}'s", "Basketball Practice"], sub=("(last one ", "🔥"),
        moments=[
            dict(slot=4, label="\"I'm not giving full effort\"", emoji="💯", parts=[(0.0, 4.2)]),
            dict(slot=5, label="Naming the play \"Banana\"", emoji="🍌", parts=[(363.4, 365.6), (366.5, 368.0), (369.0, 371.7)]),
            dict(slot=3, label="\"Coach, you made one shot today\"", emoji="🏀", parts=[(508.3, 511.0)]),
            dict(slot=2, label="Shot is never high enough", emoji="📉", parts=[(981.9, 988.1), (997.6, 1001.6)]),
            dict(slot=1, label="No water breaks, Coach", emoji="💧", parts=[(2574.3, 2577.3), (2586.2, 2588.9), (2691.8, 2695.4)]),
        ],
        fix={"marlin": "MARLON"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
