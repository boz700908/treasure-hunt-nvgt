import glob, os, subprocess, numpy as np
from faster_whisper import WhisperModel

def load16k(path):
    raw = subprocess.run(["ffmpeg","-v","quiet","-i",path,"-f","f32le","-ac","1","-ar","16000","-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

m = WhisperModel("tiny.en", device="cpu", compute_type="int8")
files = [p for p in glob.glob('/root/treasure-hunt-nvgt/sounds/r*.wav') if os.path.basename(p)[1:-4].isdigit()]
files.sort(key=lambda p: int(os.path.basename(p)[1:-4]))
out = []
for f in files:
    a = load16k(f)
    segs, info = m.transcribe(a, beam_size=5, language="en", vad_filter=True)
    txt = " ".join(s.text.strip() for s in segs).strip()
    out.append((os.path.basename(f), round(len(a)/16000, 1), txt))
    print(os.path.basename(f), '|', txt, flush=True)
open('radio-transcripts.tsv','w').write("\n".join(f"{a}\t{b}\t{c}" for a,b,c in out))
