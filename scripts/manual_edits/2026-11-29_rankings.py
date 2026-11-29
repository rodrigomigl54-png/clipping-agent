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
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-11-29")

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
    "agent": dict(
        id="amp_ranking_agent_6stars", src_dir=SRC, src="agent_6stars", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "6-Star GTA 6 Run"], sub=("(last one ", "⭐"),
        moments=[
            dict(slot=4, label="Survive 6 stars for 24h", emoji="🚨", parts=[(0.0, 12.1)]),
            dict(slot=5, label="\"What did I do to you?\"", emoji="😭", parts=[(70.4, 72.8), (76.5, 80.7)]),
            dict(slot=3, label="Snacks give 1 HP?!", emoji="🍫", parts=[(540.1, 553.4)]),
            dict(slot=2, label="\"It's over, it's over\"", emoji="💀", parts=[(695.4, 701.5), (707.0, 708.7)]),
            dict(slot=1, label="They refuse to give him 6", emoji="⭐", parts=[(1863.5, 1865.3), (1870.1, 1879.8)]),
        ],
        fix={"xamix": "SNACKS", "door.": "STAR."},
    ),
    "lambo": dict(
        id="amp_ranking_agent_lambo", src_dir=SRC, src="agent_lambo", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "Lambo Around The World Takes"], sub=("(last one ", "😭"),
        moments=[
            dict(slot=4, label="\"Are French people mean?\"", emoji="🇫🇷", parts=[(56.4, 66.5)]),
            dict(slot=5, label="Risk the Lambo for $10K?", emoji="🏎", parts=[(817.2, 832.0)]),
            dict(slot=3, label="\"Jewelry is all marketing\"", emoji="💎", parts=[(1059.8, 1066.1), (1087.4, 1093.7)]),
            dict(slot=2, label="Japan in a Lambo = no bad days", emoji="🇯🇵", parts=[(1836.6, 1842.4)]),
            dict(slot=1, label="\"I told you so\"", emoji="😭", parts=[(2632.3, 2638.6)]),
        ],
        fix={},
    ),
    "silky": dict(
        id="core_ranking_silky_thanksgiving", src_dir=SRC, src="silky_tier", out_dir=CORE,
        title=["Ranking {Silky}'s", "Thanksgiving Food Takes"], sub=("(last one ", "🥚"),
        moments=[
            dict(slot=4, label="Pho at Thanksgiving?", emoji="🍜", parts=[(555.6, 564.3)]),
            dict(slot=5, label="\"Is that calamari?\"", emoji="🦑", parts=[(643.6, 652.3)]),
            dict(slot=3, label="Cranberry sauce = kicked out", emoji="🥫", parts=[(1116.4, 1122.1), (1127.3, 1129.1)]),
            dict(slot=2, label="\"I'm destroying baked beans\"", emoji="🫘", parts=[(1019.5, 1029.5)]),
            dict(slot=1, label="Deviled eggs = never invited", emoji="🥚", parts=[(1364.0, 1368.7), (1386.0, 1394.1)]),
        ],
        fix={"fuh": "PHO", "big": "BAKED", "double": "DEVILED", "devil": "DEVILED", "cook": "KUK"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
