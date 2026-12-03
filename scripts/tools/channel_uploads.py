"""List the newest uploads of YouTube channels (videos + streams tabs) from the public channel pages.
Usage: python scripts/tools/channel_uploads.py @Handle [@Handle ...]"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from clipper.research.trends import _get  # noqa: E402


def tab(handle, t):
    try:
        h = _get(f"https://www.youtube.com/{handle}/{t}")
    except Exception as e:  # noqa: BLE001
        return [("ERR", repr(e)[:80], [], [])]
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", h)
    if not m:
        return [("NOJSON", "", [], [])]
    out = []

    def walk(o):
        if isinstance(o, dict):
            if 'lockupViewModel' in o:
                v = o['lockupViewModel']
                s = json.dumps(v)
                title = re.search(r'"title": \{"content": "(.*?)"', s)
                times = re.findall(r'"text": "(\d+:\d\d(?::\d\d)?)"', s)
                meta = re.findall(r'"content": "([^"]*(?:views|ago|Streamed)[^"]*)"', s)
                out.append((v.get('contentId'), (title.group(1) if title else '')[:60], times[:1], meta[:2]))
            for x in o.values():
                walk(x)
        elif isinstance(o, list):
            for x in o:
                walk(x)
    walk(json.loads(m.group(1)))
    return out


for h in sys.argv[1:]:
    for t in ("videos", "streams"):
        for x in tab(h, t)[:3]:
            print(h, t, x)
