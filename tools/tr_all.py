import glob, os, subprocess, numpy as np
from faster_whisper import WhisperModel
SRC = "/root/Treasure-Hunt/bin/Debug/sounds/narratives"
def load16k(p):
    raw = subprocess.run(["ffmpeg","-v","quiet","-i",p,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw,dtype=np.float32).copy()
m = WhisperModel("tiny.en", device="cpu", compute_type="int8")
files = sorted(glob.glob(SRC + "/*.wav"))
out = []
for i, f in enumerate(files):
    try:
        segs,_ = m.transcribe(load16k(f), beam_size=1, language="en", vad_filter=True)
        txt = " ".join(s.text.strip() for s in segs).strip()
    except Exception as e:
        txt = "ERR " + str(e)
    out.append((os.path.basename(f), txt))
    print(os.path.basename(f), "|", txt, flush=True)
    if i % 20 == 19:
        open("narr-transcripts.tsv","w").write("\n".join(f"{a}\t{b}" for a,b in out))
open("narr-transcripts.tsv","w").write("\n".join(f"{a}\t{b}" for a,b in out))
print("DONE", len(out))
