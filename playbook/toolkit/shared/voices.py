"""Guest episodes: write one balanced voice file per take (both mics level matched and automixed, on the take's own clock).
Run from the pipeline repo, after ingest:  uv run python <this file> wib-004 "<Ep04 folder>/Long form build/voices"
edit/edl.py uses voices/<take>.wav when it exists, so name the takes the same in both places."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path.cwd()))
from wib import audio, ff, speakers
from wib.episode import Episode

R = audio.RATE


def speech_db(x):
    """Level of the louder parts, so silence while the other person talks does not count."""
    n = len(x) // 4800
    rms = np.sqrt(np.mean(x[:n * 4800].reshape(n, 4800) ** 2, axis=1) + 1e-12)
    return 20 * np.log10(np.percentile(rms, 90))


def export(ep, out, target=-22.0):
    for take in ep.takes:
        people = list(ep.takes[take]["mics"])
        dur = ff.duration(ep.reference_file(take)); n = int(round(dur * R))
        gains = speakers.automix_gains(ep, take, 0.0, dur, R) if len(people) > 1 else np.ones((1, n), np.float32)
        y = np.zeros(n, np.float32)
        for k, p in enumerate(people):
            x = speakers.mic_track(ep, take, p, R, 0.0, dur)[:n]
            lift = target - speech_db(x)
            print(take, p, f"{lift:+.1f} dB")
            m = min(len(x), gains.shape[1]); y[:m] += x[:m] * gains[k, :m] * 10 ** (lift / 20)
        peak = float(np.abs(y).max())
        print(ff.write_wav(Path(out) / f"{take}.wav", y * min(1.0, 0.95 / max(peak, 1e-9)), R), f"{dur:.2f} s")


if __name__ == "__main__":
    export(Episode(sys.argv[1]), sys.argv[2])
