"""BenDaDonnn x Puffco GTA 6 campaign clips (owner's decision 2026-11-29) for the AMP channel.
Source: BenDaDonnn Live "GTA 6, But 1 Death = 1 Blinker…" (SE6GnECPggE), his own upload of the stream.
We only clip — no promotion text from us. The stream's "EVERY DEATH = DAB" overlay and the product boxes on the
desk are blurred; the clips keep Ben's own spoken Puffco shoutouts (campaign: a shoutout counts).
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("ranking", ROOT / "scripts/manual_edits/ranking.py")
ranking = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ranking)
SRC = str(ROOT / "assets/streams/2026-11-29")
OUT = str(ROOT / "outputs/_PRIVATE_TEST/AMP/2026-11-29")
OVERLAY = dict(box=(0.0, 0.24, 0.26, 0.34))           # "EVERY DEATH = DAB" text
DESK_L = dict(box=(0.0, 0.33, 0.21, 0.9))             # product boxes on the left of the desk cam
SPECS = {
    "boat": dict(
        id="amp_ben_gta6_boat", src_dir=SRC, src="ben_gta6", out_dir=OUT, no_board=True,
        title=["{BenDaDonnn} in GTA 6:", "\"Graphics so good\""], sub=None,
        moments=[dict(slot=1, label="", parts=[(815.0, 818.2), (847.8, 860.6), (878.9, 889.1)])],
        blur=[OVERLAY], fix={},
    ),
    "homies": dict(
        id="amp_ben_gta6_homies", src_dir=SRC, src="ben_gta6", out_dir=OUT, no_board=True,
        title=["{BenDaDonnn}'s GTA 6", "stream with the homies"], sub=None,
        moments=[dict(slot=1, label="", parts=[(3184.0, 3191.0), (4182.8, 4196.7), (4201.7, 4212.6)])],
        blur=[OVERLAY, DESK_L], fix={},
    ),
    "cheat": dict(          # added 2026-11-30
        id="amp_ben_gta6_cheat", src_dir=SRC, src="ben_gta6", out_dir=OUT.replace("2026-11-29", "2026-11-30"), no_board=True,
        title=["{BenDaDonnn} tries a", "GTA cheat code in GTA 6"], sub=None,
        moments=[dict(slot=1, label="", parts=[(3884.8, 3903.6), (3469.8, 3472.7)])],
        blur=[OVERLAY, dict(t0=3460, t1=3480, box=(0.55, 0.15, 1.0, 1.0))], fix={},
    ),
}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(SPECS):
        print(k, ranking.render(SPECS[k]), flush=True)
