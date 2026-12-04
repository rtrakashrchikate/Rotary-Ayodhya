"""Original trailer score for Teaser45, synthesised in code (no samples, no licensed music):
tanpura-like drone, brass-like braams, sub drops, barrel-drum hits with room, risers and whooshes, bells.
    python3 -I teaser/studio/proof/make_t45_sound.py out.wav
Hit times follow the cut in teaser/editing/remotion/src/Teaser45.tsx."""
import sys
import wave

import numpy as np

SR, DUR = 48000, 45.0
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(21)


def env(start, attack, decay):
    e = np.zeros(N)
    on = t >= start
    x = t[on] - start
    e[on] = np.minimum(1, x / max(attack, 1e-3)) * np.exp(-x / decay)
    return e


def lowpass(x, cutoff):
    """One-pole low-pass as a convolution with its (short) exponential impulse response."""
    a = np.exp(-2 * np.pi * cutoff / SR)
    k = (1 - a) * a ** np.arange(int(np.log(1e-6) / np.log(a)) + 1)
    return np.convolve(x, k)[: x.size]


def saw(f, ph=0.0):
    return 2 * ((f * t + ph) % 1.0) - 1


def drone():
    out = np.zeros(N)
    for f0, g in [(73.42, 1.0), (110.0, 0.55), (146.83, 0.3)]:
        v = np.zeros(N)
        for k in range(1, 12):
            v += (1 + 0.35 * np.sin(2 * np.pi * 0.13 * k * t + k)) * np.sin(2 * np.pi * f0 * k * t + rng.uniform(0, 6)) / k ** 1.1
        out += g * np.tanh(1.6 * v) * 0.22
    shape = np.interp(t, [0, 2, 14, 16.6, 23, 25.6, 25.9, 26, 31, 39.5, 44, 45],
                      [0, .5, .7, .5, .9, 1, .05, .9, .8, .8, .6, 0])
    return out * shape


def braam(start, gain, dur=3.0, root=55.0):
    """Low brass-like cluster: detuned saws on root, fifth and octave, saturated, opening then closing."""
    src = sum(saw(root * m * (1 + d)) for m in (1, 1.5, 2) for d in (-0.004, 0, 0.005))
    win = (t >= start - 0.05) & (t < start + dur + 1.5)
    x = np.zeros(N)
    x[win] = src[win]
    x = np.tanh(2.2 * x / 9)
    x = lowpass(x * env(start, 0.06, dur * 0.55), 900)
    return gain * x


def sub(start, gain, f0=60, f1=28, decay=1.8):
    x = np.clip(t - start, 0, None)
    f = f1 + (f0 - f1) * np.exp(-x * 2.5)
    return gain * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(start, 0.004, decay)


def drum(start, gain, hi=140, lo=55, decay=0.4):
    x = np.clip(t - start, 0, None)
    f = lo + (hi - lo) * np.exp(-x * 20)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(start, 0.001, decay)
    slap = np.convolve(rng.normal(0, 1, N), np.ones(5) / 5, mode="same") * env(start, 0.0005, 0.025)
    return gain * (body + 0.45 * slap)


def bell(start, f, gain, decay=4.0):
    parts = [(1, 1), (2.76, 0.5), (5.4, 0.25), (8.93, 0.12), (0.5, 0.4)]
    return gain * sum(g * np.sin(2 * np.pi * f * r * t) * env(start, 0.004, decay / (1 + r / 3)) for r, g in parts)


def whoosh(start, gain, length=0.9):
    """Filtered-noise sweep for a text reveal."""
    n = rng.normal(0, 1, N)
    x = np.clip((t - start) / length, 0, 1)
    shape = np.sin(np.pi * x) ** 2 * ((t >= start) & (t < start + length))
    hp = n - np.convolve(n, np.ones(12) / 12, mode="same")
    return gain * hp * shape


def riser(end, length, gain):
    x = np.clip((t - (end - length)) / length, 0, 1) * (t < end)
    f = 80 + 900 * x ** 2
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    n = rng.normal(0, 1, N)
    hp = n - np.convolve(n, np.ones(20) / 20, mode="same")
    return gain * (0.5 * tone + hp) * x ** 3


def reverb(x, seconds=2.8, mix=0.3):
    n = int(SR * seconds)
    ir = rng.normal(0, 1, n) * np.exp(-np.arange(n) / (SR * seconds / 6))
    ir /= np.sqrt((ir ** 2).sum())
    size = 1 << int(np.ceil(np.log2(x.size + n)))
    wet = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[: x.size]
    return (1 - mix) * x + mix * wet


mix = drone()
# cold open and story beats
mix += whoosh(0.2, 0.25, 1.2) + sub(0.35, 0.5)
for h in (3.0, 7.8, 9.6):
    mix += drum(h, 0.9) + sub(h, 0.5, decay=1.0)
mix += whoosh(5.1, 0.25) + bell(5.3, 392.0, 0.25)
mix += bell(11.5, 523.25, 0.3) + bell(11.8, 784.0, 0.15)
mix += riser(14.2, 2.4, 0.18)
# the divine war: braam
mix += braam(14.2, 1.0, 2.6) + sub(14.2, 0.9) + drum(14.2, 1.0, 120, 45, 0.9)
# montage: drum run on the cuts, doubling, then a fill
cuts = [16.6, 17.7, 18.7, 19.55, 20.35, 21.05, 21.75, 22.35, 23.0]
for i, c in enumerate(cuts):
    mix += drum(c, 1.0) + sub(c, 0.35, decay=0.6)
    nxt = cuts[i + 1] if i + 1 < len(cuts) else 23.0
    for k in (0.25, 0.5, 0.75):
        tt = c + k * (nxt - c)
        if tt < 23.0:
            mix += drum(tt, 0.45, 220, 120, 0.15)
mix += braam(23.0, 0.6, 2.4, 41.2) + whoosh(23.0, 0.2)
mix += riser(25.6, 2.6, 0.3)
# silence 25.6-26.0, then the title
mix[(t > 25.62) & (t < 26.0)] *= 0.02
mix += braam(26.0, 1.3, 4.0) + sub(26.0, 1.2, 70, 25, 2.5) + drum(26.0, 1.1, 110, 40, 1.2)
mix += bell(26.05, 293.66, 0.55, 6.0) + bell(27.3, 440.0, 0.25, 5.0) + whoosh(27.25, 0.15)
# Pune, get ready
mix += whoosh(31.4, 0.2) + bell(31.6, 587.33, 0.22, 4.0)
mix += drum(34.8, 0.9) + sub(34.8, 0.6) + drum(37.6, 0.9) + sub(37.6, 0.6)
mix += riser(39.5, 1.9, 0.22)
# dates
mix += braam(39.5, 1.0, 4.5, 36.71) + sub(39.5, 1.0, 65, 26, 3.0) + bell(39.55, 293.66, 0.45, 7.0)

left, right = reverb(mix), reverb(np.roll(mix, 300))
st = np.stack([left, right], 1)
st = np.tanh(1.3 * st / np.abs(st).max()) / np.tanh(1.3)
st *= 10 ** (-2 / 20) * (np.clip(t / 0.05, 0, 1) * np.clip((DUR - t) / 0.8, 0, 1))[:, None]
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((st * 32767).astype("<i2").tobytes())
print("wrote", sys.argv[1], f"{DUR:.1f}s")
