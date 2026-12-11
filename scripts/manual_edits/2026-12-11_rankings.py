"""Ranking clips 2026-12-11 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  cfa       Stable "I Tried Every Item From Chick-Fil-A!" (aB8gVm6EsTA) with Lacy — "fat people"/"pedo"/church jokes left out  [CORE]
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
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
