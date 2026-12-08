"""Ranking clips 2026-12-08 (format: scripts/manual_edits/ranking.py, no SFX). Moments found and cut by us from the
creators' own uploads (free vidIQ import, 360p).
  emma      Agent 00 "I Got Banned From Emma AI.." (l46JDWAEHUw) — slur-bait section (7:30-11:30) left out          [AMP]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-12-08")
AMP = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-12-08")
CORE = str(ROOT / "outputs/_PRIVATE_TEST/CORE/2026-12-08")

SPECS = {
    "emma": dict(
        id="amp_ranking_agent_vs_ai_emma", src_dir=SRC, src="agent_emma", out_dir=AMP,
        title=["Ranking {Agent 00}", "vs AI Girl Moments"], sub=("(last one ", "🤖"),
        moments=[
            dict(slot=4, label="\"Show me your mute button\"", emoji="🔇", parts=[(112.0, 121.2)]),
            dict(slot=5, label="\"Stop nodding\"", emoji="🙂‍↕️", parts=[(211.0, 219.5)]),
            dict(slot=3, label="\"You a scraper\"", emoji="🕸", parts=[(553.0, 564.3)]),
            dict(slot=2, label="His dog is named Duke Dennis", emoji="🐶", parts=[(956.0, 964.2), (979.0, 984.6)]),
            dict(slot=1, label="Fake-cried until she hung up", emoji="😭", parts=[(1246.0, 1253.5), (1323.0, 1331.5)]),
        ],
        fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
