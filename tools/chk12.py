import subprocess, numpy as np
from faster_whisper import WhisperModel
def load16k(p):
    raw = subprocess.run(["ffmpeg","-v","quiet","-i",p,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw,dtype=np.float32).copy()
m = WhisperModel("tiny.en", device="cpu", compute_type="int8")
for f in ["../sounds/r12.wav"]:
    a = load16k(f)
    segs,_ = m.transcribe(a, beam_size=5, language="en", vad_filter=False)
    print(f, "->", " ".join(s.text.strip() for s in segs))
