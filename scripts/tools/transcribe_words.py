"""Word-level transcript for find_moments / ranking.py: writes <video>.words.json = {rms, segs:[{s,e,t,w:[[word,t]]}]}.
Usage: python scripts/tools/transcribe_words.py <video.mp4> [...]   (faster-whisper small.en, CPU int8)"""
import json
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

m = WhisperModel("small.en", compute_type="int8", cpu_threads=8)
for f in sys.argv[1:]:
    out = f.rsplit('.', 1)[0] + '.words.json'
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                       capture_output=True).stdout
    x = np.frombuffer(p, np.int16).astype(np.float32) / 32768
    rms = [float(np.sqrt(np.mean(x[i:i + 16000] ** 2))) for i in range(0, len(x), 16000)]
    segs, _ = m.transcribe(x, word_timestamps=True, condition_on_previous_text=False, vad_filter=True)
    segs = [{"s": round(s.start, 2), "e": round(s.end, 2), "t": s.text.strip(),
             "w": [[w.word.strip(), round(w.start, 2)] for w in s.words]} for s in segs]
    json.dump({"rms": rms, "segs": segs}, open(out, "w"))
    print(f, len(segs), flush=True)
