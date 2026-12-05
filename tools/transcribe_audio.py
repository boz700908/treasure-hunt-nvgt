#!/usr/bin/env python3
"""只转录“真人录制”的那批（r*.wav、intro、menu*、mnureg*），用 base.en 提高准确度。"""
import pathlib, time, wave
import numpy as np
from faster_whisper import WhisperModel

ROOT = pathlib.Path("/root/Treasure-Hunt/bin/Debug/sounds")
OUT = pathlib.Path("/root/th-transcripts-story.tsv")

def main():
    files = []
    files += sorted(ROOT.glob("r[0-9]*.wav"))
    for name in ("intro.wav",):
        if (ROOT / "narratives" / name).exists():
            files.append(ROOT / "narratives" / name)
    files += sorted((ROOT / "narratives").glob("menu*.wav"))
    files += sorted((ROOT / "narratives").glob("mnureg*.wav"))
    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    t0 = time.time()
    rows = []
    for i, p in enumerate(files, 1):
        try:
            w = wave.open(str(p))
            raw = w.readframes(w.getnframes())
            sr = w.getframerate()
            w.close()
            audio = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
            if sr != 16000:   # faster-whisper 按 16k 处理，必须先重采样
                n_out = int(len(audio) * 16000 / sr)
                audio = np.interp(np.linspace(0, len(audio) - 1, n_out),
                                  np.arange(len(audio)), audio).astype(np.float32)
            segs, info = model.transcribe(audio, language="en", beam_size=5, vad_filter=False)
            text = " ".join(s.text.strip() for s in segs).strip()
            dur = round(info.duration, 2)
        except Exception as e:
            text, dur = f"<ERR {e}>", 0
        rows.append((str(p.relative_to(ROOT)), dur, text))
        print(f"[{i}/{len(files)}] {p.name} ({dur}s): {text}", flush=True)
        with open(OUT, "w", encoding="utf-8") as f:
            for rel, d, txt in rows:
                f.write(f"{rel}\t{d}\t{txt}\n")
    print(f"done {len(rows)} files in {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
