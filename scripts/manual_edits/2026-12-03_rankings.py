"""Ranking clips 2026-12-03 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  silky   Silky "We Ate EVERY Item On The Cheesecake Factory's Menu!" (CMZ2PxAObNE)                  [CORE]
  stable  Stable Ronaldo "Reacting To Videos With 0 Views.." (YyAPdMWze2Q) — only Stable's commentary  [CORE]
  lacy    Lacy "I Paid The BEST Fortnite Pros to Carry Me.." (NLJCQEe99dE)                          [CORE]
  agent   Agent 00 Gaming "I Found a Way to Survive 6 Stars in GTA 6" (So50P5BV8kk)                 [AMP]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-03")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-03")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-03")

SPECS = {
    "silky": dict(
        id="core_ranking_silky_cheesecake", src_dir=SRC, src="silky_cheesecake", out_dir=CORE,
        title=["Ranking {Silky}'s", "Cheesecake Factory Mukbang"], sub=("(last one ", "🍰"),
        moments=[
            dict(slot=4, label="The fried mac pack", emoji="🧀", parts=[(533.4, 545.0)]),
            dict(slot=5, label="\"What is a mukbang if...\"", emoji="🥑", parts=[(596.1, 605.5)]),
            dict(slot=3, label="The countdown argument", emoji="⏱", parts=[(249.9, 260.9), (266.4, 269.4)]),
            dict(slot=2, label="\"That sauce is insane\"", emoji="🔥", parts=[(923.3, 933.1)]),
            dict(slot=1, label="\"I'm done, I'm a crumb\"", emoji="🍰", parts=[(1574.4, 1578.1), (1583.8, 1588.5), (1596.4, 1598.5)]),
        ],
        fix={"fuh": "PHO"},
    ),
    "lacy": dict(
        id="core_ranking_lacy_pros", src_dir=SRC, src="lacy_pros", out_dir=CORE,
        title=["Ranking {Lacy}'s", "Pro-Carried FNCS"], sub=("(last one ", "🏆"),
        moments=[
            dict(slot=4, label="Paid Rise & Clix to carry him", emoji="💸", parts=[(7.3, 21.9)]),
            dict(slot=5, label="\"I'll get you a gun\"", emoji="🔫", parts=[(516.9, 528.6)]),
            dict(slot=3, label="\"Lacy, good job!\"", emoji="👏", parts=[(858.8, 866.5)]),
            dict(slot=2, label="Lacy gets the kill", emoji="🎯", parts=[(1053.3, 1063.3)]),
            dict(slot=1, label="\"I got the champ\"", emoji="🏆", parts=[(721.8, 740.8)]),
        ],
        fix={"lacey,": "LACY,", "lacey": "LACY", "clicks": "CLIX"},
    ),
    "agent": dict(
        id="amp_ranking_agent_6stars_2", src_dir=SRC, src="agent_6stars2", out_dir=AMP,
        title=["Ranking {Agent 00}'s", "6-Star Escape Attempts"], sub=("(last one ", "😭"),
        moments=[
            dict(slot=4, label="All that prep, ended by a Humvee", emoji="🚙", parts=[(84.1, 98.8)]),
            dict(slot=5, label="\"Why am I proud of myself?\"", emoji="🏃", parts=[(515.9, 520.7)]),
            dict(slot=3, label="Lost 5 stars in a taxi?!", emoji="🚕", parts=[(1362.8, 1375.6)]),
            dict(slot=2, label="\"What are the odds?!\"", emoji="🎲", parts=[(3444.8, 3450.1)]),
            dict(slot=1, label="\"I'm a civilian, man\"", emoji="😭", parts=[(3747.0, 3761.5)]),
        ],
        fix={"hunby": "HUMVEE"},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
