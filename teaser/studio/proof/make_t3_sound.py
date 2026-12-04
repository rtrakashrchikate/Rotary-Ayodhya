"""Original score for Teaser v3 (Teaser3), synthesised in code: no samples, no licensed music.
Written to carry on phone speakers (most energy 150 Hz - 3 kHz), not only on headphones:
  - choir pad: detuned saw voices through "aa" vowel formants (FFT filter), chords on D (Sa)
  - bansuri-like flute: raga Bhupali phrases (Sa Re Ga Pa Dha), breath noise, delayed vibrato
  - dhol: bass head plus a bright treble head; braams opened up to 2 kHz; risers, bells, sub drops
  - a true digital silence (31.8-32.4 s) before the title
    python3 -I teaser/studio/proof/make_t3_sound.py out.wav
Times follow teaser/editing/remotion/src/Teaser3.tsx."""
import sys
import wave

import numpy as np

SR, DUR = 48000, 45.0
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(33)
SA = 146.83                                     # D3; melody an octave up
R = {"S": 1, "R": 9 / 8, "G": 5 / 4, "P": 3 / 2, "D": 5 / 3, "S'": 2, "R'": 9 / 4, "G'": 5 / 2}


def env(start, attack, decay):
    e = np.zeros(N)
    on = t >= start
    x = t[on] - start
    e[on] = np.minimum(1, x / max(attack, 1e-3)) * np.exp(-x / decay)
    return e


def gate(start, end, a=0.3, r=0.6):
    return np.clip((t - start) / a, 0, 1) * np.clip((end - t) / r, 0, 1)


def lowpass(x, cutoff):
    k = np.exp(-2 * np.pi * cutoff / SR)
    h = (1 - k) * k ** np.arange(int(np.log(1e-6) / np.log(k)) + 1)
    return np.convolve(x, h)[: x.size]


def fft_filter(x, bands):
    """Multiply the spectrum by a sum of gaussian bumps (centre Hz, width Hz, gain)."""
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(x.size, 1 / SR)
    g = sum(gn * np.exp(-0.5 * ((fr - c) / w) ** 2) for c, w, gn in bands)
    return np.fft.irfft(X * g, x.size)


def saw(f):
    return 2 * ((np.cumsum(np.broadcast_to(f, t.shape)) / SR) % 1.0) - 1


# ------------------------------------------------------------------ instruments
def choir(chords):
    """chords: list of (start, end, [ratios]) on SA. Formant-filtered saw ensemble."""
    out = np.zeros(N)
    for st, en, ratios in chords:
        g = gate(st, en, 0.8, 1.2)
        for r in ratios:
            for d in (-0.006, 0.0, 0.007):
                vib = 1 + 0.004 * np.sin(2 * np.pi * (5.0 + d * 100) * t + rng.uniform(0, 6))
                out += g * saw(SA * 2 * r * (1 + d) * vib) * 0.12
    return fft_filter(out, [(730, 120, 1.0), (1090, 150, 0.7), (2440, 250, 0.35), (300, 120, 0.4)])


def flute(notes):
    """notes: (start, swara, duration). Sine with soft harmonics, breath, vibrato after 0.25 s."""
    out = np.zeros(N)
    breath_env = np.zeros(N)
    for st, sw, du in notes:
        f0 = SA * 2 * R[sw]
        x = np.clip(t - st, 0, None)
        vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * x) * np.clip((x - 0.25) / 0.3, 0, 1)
        ph = 2 * np.pi * np.cumsum(f0 * vib) / SR
        tone = np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
        g = np.clip(x / 0.08, 0, 1) * np.clip((st + du - t) / 0.25, 0, 1) * (t >= st)
        out += g * tone * 0.5
        breath_env += g
    breath = fft_filter(rng.normal(0, 1, N) * np.clip(breath_env, 0, 1), [(1400, 500, 1.0), (3000, 900, 0.5)])
    return out + 0.25 * breath


def braam(start, gain, dur=3.0, root=SA / 2):
    src = sum(saw(root * m * (1 + d)) for m in (1, 1.5, 2, 3) for d in (-0.004, 0, 0.005))
    w = (t >= start - 0.05) & (t < start + dur + 1.5)
    x = np.zeros(N)
    x[w] = src[w]
    x = np.tanh(2.0 * x / 8)
    return gain * lowpass(x * env(start, 0.05, dur * 0.5), 2000)


def dhol(start, gain, bass=True, treble=True):
    x = np.clip(t - start, 0, None)
    out = np.zeros(N)
    if bass:
        f = 70 + 60 * np.exp(-x * 25)
        out += np.sin(2 * np.pi * np.cumsum(f) / SR) * env(start, 0.001, 0.32)
        out += 0.5 * np.sin(2 * np.pi * np.cumsum(2.3 * f) / SR) * env(start, 0.001, 0.12)
    if treble:
        n = rng.normal(0, 1, N) * env(start, 0.0005, 0.05)
        out += 0.6 * fft_filter(n, [(900, 400, 1.0), (2600, 900, 0.6)]) * 3
        out += 0.4 * np.sin(2 * np.pi * 410 * t) * env(start, 0.001, 0.09)
    return gain * out


def taiko(start, gain):
    x = np.clip(t - start, 0, None)
    f = 55 + 95 * np.exp(-x * 14)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(start, 0.002, 0.9)
    over = 0.4 * np.sin(2 * np.pi * np.cumsum(2.7 * f) / SR) * env(start, 0.002, 0.25)
    crack = rng.normal(0, 1, N) * env(start, 0.0005, 0.04)
    return gain * (body + over + 0.5 * crack)


def sub(start, gain, f0=65, f1=30, decay=1.6):
    x = np.clip(t - start, 0, None)
    f = f1 + (f0 - f1) * np.exp(-x * 2.5)
    return gain * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(start, 0.004, decay)


def bell(start, f, gain, decay=4.0):
    parts = [(1, 1), (2.76, 0.5), (5.4, 0.25), (8.93, 0.12), (0.5, 0.4)]
    return gain * sum(g * np.sin(2 * np.pi * f * r * t) * env(start, 0.003, decay / (1 + r / 3)) for r, g in parts)


def riser(end, length, gain):
    x = np.clip((t - (end - length)) / length, 0, 1) * (t < end)
    n = rng.normal(0, 1, N)
    hp = n - np.convolve(n, np.ones(10) / 10, mode="same")
    tone = np.sin(2 * np.pi * np.cumsum(200 + 1400 * x ** 2) / SR)
    return gain * (hp * 0.7 + 0.4 * tone) * x ** 3


def whoosh(start, gain, length=0.8):
    n = rng.normal(0, 1, N)
    hp = n - np.convolve(n, np.ones(8) / 8, mode="same")
    x = np.clip((t - start) / length, 0, 1)
    return gain * hp * np.sin(np.pi * x) ** 2 * ((t >= start) & (t < start + length))


def ghungroo(start, end, every, gain):
    out = np.zeros(N)
    for k in np.arange(start, end, every):
        out += rng.normal(0, 1, N) * env(k, 0.002, 0.035)
    return gain * fft_filter(out, [(6000, 2000, 1.0)])


def drone():
    out = np.zeros(N)
    for f0, g in [(SA / 2, 1.0), (SA * 0.75, 0.55), (SA, 0.35)]:
        v = sum((1 + 0.35 * np.sin(2 * np.pi * 0.13 * k * t + k)) * np.sin(2 * np.pi * f0 * k * t) / k ** 1.0
                for k in range(1, 16))
        out += g * np.tanh(1.4 * v) * 0.2
    return out


# ------------------------------------------------------------------ the cue
mix = np.zeros(N)
# hook: four slams
for h in (0, 0.45, 0.9, 1.35):
    mix += taiko(h, 1.0) + braam(h, 0.35, 0.4) + sub(h, 0.4, decay=0.5)
mix += whoosh(1.5, 0.35, 0.8)
# credits bed
bed = drone() * gate(2.3, 26.0, 1.0, 0.3) * np.interp(t, [2.3, 24.8], [0.55, 1.0])
mix += bed
mix += choir([(2.4, 13.7, [1, 1.5]), (13.7, 21.1, [1, 1.25, 1.5]), (21.1, 26.0, [1.125, 1.5, 2])]) * np.interp(t, [2.3, 25], [0.5, 1.0])
mix += flute([(3.0, "S'", 0.9), (3.9, "D", 0.5), (4.4, "P", 1.4), (6.6, "G", 0.6), (7.2, "R", 0.5), (7.7, "G", 1.8),
              (10.3, "P", 0.7), (11.0, "D", 0.6), (11.6, "S'", 1.9), (14.0, "R'", 0.8), (14.8, "S'", 0.5),
              (15.3, "D", 0.5), (15.8, "P", 1.6), (17.7, "G", 0.6), (18.3, "P", 0.6), (18.9, "D", 0.5),
              (19.4, "S'", 1.5), (21.3, "G'", 0.9), (22.2, "R'", 0.6), (22.8, "S'", 1.8)]) * 0.9
for c in (2.3, 6.3, 10.0, 13.7, 17.4, 21.1):
    mix += taiko(c, 0.55) + bell(c + 0.05, SA * 4, 0.12, 3.0)
for b in np.arange(2.3, 24.8, 0.925):                                   # heartbeat, then building
    mix += dhol(b, 0.35 + 0.35 * (b - 2.3) / 22.5, treble=b > 10)
mix += ghungroo(13.7, 24.8, 0.2312, 0.12) + ghungroo(21.1, 24.8, 0.1156, 0.08)
# the gold comes alive
mix += riser(26.0, 2.6, 0.35)
mix += braam(26.0, 1.0, 2.6) + taiko(26.0, 1.2) + sub(26.0, 0.9)
mix += choir([(26.0, 28.4, [1, 1.25, 1.5, 2])]) * 1.3
# drum montage, 16ths, hits on the cuts
for c in (28.4, 29.0, 29.55, 30.1, 30.65, 31.2):
    mix += taiko(c, 0.95) + sub(c, 0.3, decay=0.4)
for k in np.arange(28.4, 31.8, 0.1375):
    mix += dhol(k, 0.45, bass=(round((k - 28.4) / 0.1375) % 4 == 0))
mix += riser(31.8, 3.4, 0.4)
# title
mix += taiko(32.4, 1.3) + braam(32.4, 1.2, 4.5) + sub(32.4, 1.2, 70, 26, 3.0) + bell(32.45, SA * 2, 0.5, 7.0)
mix += choir([(32.4, 39.6, [1, 1.25, 1.5, 2])]) * 1.2 + drone() * gate(32.4, 45, 0.5, 1.0) * 0.6
mix += flute([(34.4, "S'", 0.8), (35.2, "R'", 0.6), (35.8, "G'", 2.2), (38.2, "R'", 0.5), (38.7, "S'", 1.2)])
# dates
mix += taiko(39.6, 1.2) + braam(39.6, 1.0, 4.5, SA / 2 * 4 / 3) + sub(39.6, 1.0) + bell(39.65, SA * 3, 0.35, 6.0)
mix += choir([(39.6, 45.0, [4 / 3 / 2 * 2, 5 / 3, 2])]) * 1.0
for k in (41.45, 43.3):
    mix += taiko(k, 0.6)


def reverb(x, seconds=2.4, mix_=0.25):
    n = int(SR * seconds)
    ir = rng.normal(0, 1, n) * np.exp(-np.arange(n) / (SR * seconds / 6))
    ir /= np.sqrt((ir ** 2).sum())
    size = 1 << int(np.ceil(np.log2(x.size + n)))
    return (1 - mix_) * x + mix_ * np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[: x.size]


L, Rr = reverb(mix), reverb(np.roll(mix, 280))
st = np.stack([L, Rr], 1)
# phone-speaker shaping: tame the sub below ~45 Hz, lift 1-4 kHz presence a little
fr = np.fft.rfftfreq(N, 1 / SR)
shape = 1 - 0.6 * np.exp(-0.5 * (fr / 30) ** 2) + 0.25 * np.exp(-0.5 * ((fr - 2500) / 1500) ** 2)
for ch in range(2):
    st[:, ch] = np.fft.irfft(np.fft.rfft(st[:, ch]) * shape, N)
st = np.tanh(1.3 * st / np.abs(st).max()) / np.tanh(1.3)
st[(t >= 31.8) & (t < 32.4)] = 0.0                                      # true silence before the title
st *= 10 ** (-2 / 20) * (np.clip(t / 0.01, 0, 1) * np.clip((DUR - t) / 0.7, 0, 1))[:, None]
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((st * 32767).astype("<i2").tobytes())
print("wrote", sys.argv[1], f"{DUR:.1f}s")
