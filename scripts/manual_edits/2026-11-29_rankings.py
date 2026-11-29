"""Ranking clips 2026-11-29 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
group's own upload (free vidIQ import, 360p).
  amp  AMP "AMP FLIGHT SCHOOL" (Q9wmqDVjO-8, AMP channel)                                                   [AMP]
Not made: AMP/CORE reactions to Nickeh30 — they are inside full-stream VODs (e.g. JasonTheWeen VODs "I Left CORE
FULL Stream!", 7:53:00), far over the free 299 MB import limit.
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-11-29")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-11-29")

SPECS = {
    "amp": dict(
        id="amp_ranking_flight_school", src_dir=SRC, src="amp_flight", out_dir=AMP, crop_bottom=0.2,
        title=["Ranking {AMP}'s", "Flight School Moments"], sub=("(last one ", "✈"),
        moments=[
            dict(slot=4, label="\"Are you slow?\"", emoji="📋", parts=[(346.0, 349.8), (351.1, 355.1)]),
            dict(slot=5, label="Agent: \"This is actually hard\"", emoji="😰", parts=[(914.7, 925.2)]),
            dict(slot=3, label="A parachute for the plane?", emoji="🪂", parts=[(1067.2, 1073.9)]),
            dict(slot=2, label="\"How does it feel to be losers?\"", emoji="🫡", parts=[(1607.1, 1614.1), (1618.0, 1618.9)]),
            dict(slot=1, label="Engine stall mid-air", emoji="✈", parts=[(1926.7, 1934.0), (1955.0, 1961.6)]),
        ],
        fix={"dook": "DUKE", "mccollum,": "MCCOLLUM,"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
