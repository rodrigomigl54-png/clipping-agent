"""Ranking clips 2026-12-04 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  convict  Agent 00 Gaming "An Ex-Convict Judges GTA 6 Crimes.." (czCMdPQbgQ4)                         [AMP]
  cheater  Agent 00 "She's Dating a Serial Cheater.." (XTwKfK7tqBU) — only Agent's own commentary       [AMP]
  la       Silky "Exploring Los Angeles With JasonTheWeen!" (0l_2Wf22F4I)                            [CORE]
  tourney  Lacy "I Hosted a $25,000 Fortnite Tournament" (3TxnjEUOI08)                               [CORE]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-04")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-04")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-04")

SPECS = {
    "convict": dict(
        id="amp_ranking_agent_ex_convict", src_dir=SRC, src="agent_convict", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "Ex-Convict GTA 6 Reviews"], sub=("(last one ", "🚔"),
        moments=[
            dict(slot=4, label="\"He needs a whole new face\"", emoji="🎭", parts=[(46.4, 57.3)]),
            dict(slot=5, label="Duffel bag = \"just laundry\"", emoji="👜", parts=[(99.4, 107.4)]),
            dict(slot=3, label="Cops can take your Ring cam", emoji="📹", parts=[(472.6, 478.8)]),
            dict(slot=2, label="Did Lucia snitch?!", emoji="🤫", parts=[(944.0, 953.9)]),
            dict(slot=1, label="Hacked ankle monitor = fake", emoji="🚔", parts=[(1297.6, 1308.5)]),
        ],
        fix={"confic.": "CONVICT.", "confic": "CONVICT"},
    ),
    "cheater": dict(
        id="amp_ranking_agent_cheater", src_dir=SRC, src="agent_cheater", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "Serial Cheater Takes"], sub=("(last one ", "🕵"),
        moments=[
            dict(slot=4, label="\"Why are you special?\"", emoji="🤨", parts=[(42.1, 46.9)]),
            dict(slot=5, label="Only if it was Chappelle's box", emoji="📦", parts=[(1009.9, 1020.0)]),
            dict(slot=3, label="\"It's a charger, bro\"", emoji="🔌", parts=[(1389.0, 1396.8)]),
            dict(slot=2, label="\"She's the female LeBron\"", emoji="🏀", parts=[(2545.9, 2556.7)]),
            dict(slot=1, label="\"She's a CIA agent\"", emoji="🕵", parts=[(2767.8, 2777.8)]),
        ],
        fix={},
    ),
    "la": dict(
        id="core_ranking_silky_jason_la", src_dir=SRC, src="silky_jason_la", out_dir=CORE,
        title=["Ranking {Silky} & {Jason}'s", "LA Day Out"], sub=("(last one ", "🛵"),
        moments=[
            dict(slot=4, label="CORE book club?", emoji="📚", parts=[(1712.1, 1714.7), (1725.7, 1732.0)]),
            dict(slot=5, label="Rainy-day business advice", emoji="🌧", parts=[(705.3, 718.6)]),
            dict(slot=3, label="\"He knows what I want\"", emoji="✊", parts=[(795.8, 809.4)]),
            dict(slot=2, label="Jason's CS degree", emoji="💻", parts=[(1808.6, 1819.1)]),
            dict(slot=1, label="Sharing one moped", emoji="🛵", parts=[(428.6, 441.8)]),
        ],
        fix={},
    ),
    "tourney": dict(
        id="core_ranking_lacy_tourney", src_dir=SRC, src="lacy_tourney", out_dir=CORE,
        title=["Ranking {Lacy}'s", "$25,000 Fortnite Tournament"], sub=("(last one ", "💰"),
        moments=[
            dict(slot=4, label="Pros + creators, $25K", emoji="🎮", parts=[(0.0, 5.5), (429.4, 432.6)]),
            dict(slot=5, label="\"This website is trash!\"", emoji="💻", parts=[(1364.9, 1376.6)]),
            dict(slot=3, label="Best solo clip he's seen", emoji="🔥", parts=[(782.5, 784.7), (789.3, 795.7)]),
            dict(slot=2, label="\"This is anybody's game!\"", emoji="😱", parts=[(1619.4, 1631.8)]),
            dict(slot=1, label="And the winner is...", emoji="💰", parts=[(2201.7, 2211.0), (2218.8, 2221.6), (2229.5, 2235.0)]),
        ],
        fix={"$25": "$25,000", ",000": ""},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
