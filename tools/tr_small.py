import os, subprocess, numpy as np
from faster_whisper import WhisperModel
SRC = "/root/Treasure-Hunt/bin/Debug/sounds/narratives"
WANT = ("i1 i2 i3 nchest nnothing ncdoor ncldoor nodoor npannel1 npanel1 nmachine nlaser "
        "nreflector nmissile nrmissile nglmissile nbomb nguard ngkey nhealth nportal nwall "
        "ncmine ngmine nbrutus nmunawar npos1 npos2 npos3 npos4 npos5 npos6 nsavegame3 "
        "nloadsuccessful nbuyamunition1 nbuyamunition2 nbuyamunition3").split()
def load16k(p):
    raw = subprocess.run(["ffmpeg","-v","quiet","-i",p,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw,dtype=np.float32).copy()
m = WhisperModel("small.en", device="cpu", compute_type="int8")
out = []
for name in WANT:
    f = os.path.join(SRC, name + ".wav")
    if not os.path.exists(f):
        print(name, "| <missing>", flush=True); continue
    segs,_ = m.transcribe(load16k(f), beam_size=5, language="en", vad_filter=True)
    txt = " ".join(s.text.strip() for s in segs).strip()
    out.append((name, txt))
    print(name, "|", txt, flush=True)
    open("narr-small.tsv","w").write("\n".join(f"{a}\t{b}" for a,b in out))
print("DONE")
