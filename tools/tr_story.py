import subprocess, numpy as np, json
from faster_whisper import WhisperModel
def load16k(p):
    raw = subprocess.run(["ffmpeg","-v","quiet","-i",p,"-f","f32le","-ac","1","-ar","16000","-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()
m = WhisperModel("tiny.en", device="cpu", compute_type="int8")
a = load16k("../sounds/trailers/storyline.mp3")
segs, info = m.transcribe(a, beam_size=1, language="en", vad_filter=True)
out = []
for s in segs:
    out.append({"start": round(s.start,2), "end": round(s.end,2), "text": s.text.strip()})
json.dump(out, open("storyline_segments.json","w"), ensure_ascii=False, indent=1)
print("segments:", len(out), "duration:", info.duration)
for s in out[:6]: print(s["start"], s["end"], s["text"][:60])
