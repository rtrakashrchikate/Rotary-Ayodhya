"""Original sound for the 14 s proof, synthesised in code (no samples, no licensed music):
a tanpura-like drone on Sa and Pa, a temple-bell shimmer when the eye awakens, a low swell and a bowstring
release when the relief comes alive, and a deep impact with a bell for the title.
    python3 -I teaser/studio/proof/make_sound.py out.wav
"""
import sys
import wave

import numpy as np

SR, DUR = 48000, 14.0
t = np.arange(int(SR * DUR)) / SR
rng = np.random.default_rng(7)


def env(start, attack, decay, length=None):
    e = np.zeros_like(t)
    on = t >= start
    x = t[on] - start
    e[on] = np.minimum(1, x / max(attack, 1e-3)) * np.exp(-x / decay)
    if length is not None:
        e[t > start + length] *= np.exp(-(t[t > start + length] - start - length) / 0.3)
    return e


def drone():
    out = np.zeros_like(t)
    for f0, gain in [(73.42, 1.0), (110.0, 0.6), (146.83, 0.35)]:   # Sa (D2), Pa, upper Sa
        voice = np.zeros_like(t)
        for k in range(1, 14):
            beat = 1 + 0.35 * np.sin(2 * np.pi * (0.13 * k) * t + k)   # slow jawari-like shimmer
            voice += beat * np.sin(2 * np.pi * f0 * k * t + rng.uniform(0, 6)) / k ** 1.1
        out += gain * np.tanh(1.6 * voice) * 0.25
    swell = np.clip(t / 2.0, 0, 1) * (0.55 + 0.45 * np.clip((t - 5.5) / 5.5, 0, 1))
    return out * swell * np.clip((14 - t) / 1.2, 0, 1)


def bell(start, f, gain, decay=3.0):
    partials = [(1, 1), (2.76, 0.5), (5.4, 0.25), (8.93, 0.12), (0.5, 0.4)]
    s = sum(g * np.sin(2 * np.pi * f * r * t) * env(start, 0.004, decay / (1 + r / 3)) for r, g in partials)
    return gain * s


def swell(start, length, gain):
    noise = rng.normal(0, 1, t.size)
    low = np.convolve(noise, np.ones(400) / 400, mode="same")   # rumble
    x = np.clip((t - start) / length, 0, 1)
    return gain * low * x ** 2 * (t < start + length + 0.2)


def pluck(start, f, gain, decay=1.2):
    n, period = int(SR * 2.5), int(SR / f)
    buf = rng.uniform(-1, 1, period)
    out = np.zeros(n)
    for i in range(n):                        # Karplus-Strong string
        out[i] = buf[i % period]
        buf[i % period] = 0.996 * 0.5 * (buf[i % period] + buf[(i + 1) % period])
    s = np.zeros_like(t)
    i0 = int(start * SR)
    s[i0:i0 + n] = out[: t.size - i0]
    return gain * s * env(start, 0.001, decay)


def impact(start, gain):
    x = np.clip(t - start, 0, None)
    f = 55 * np.exp(-x * 1.5) + 32
    phase = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(phase) * env(start, 0.005, 1.4)
    crack = rng.normal(0, 1, t.size) * env(start, 0.001, 0.08)
    return gain * (body + 0.3 * crack)


def reverb(x, seconds=2.2, mix=0.28):
    n = int(SR * seconds)
    ir = rng.normal(0, 1, n) * np.exp(-np.arange(n) / (SR * seconds / 6))
    ir /= np.sqrt((ir ** 2).sum())
    size = 1 << int(np.ceil(np.log2(x.size + n)))
    wet = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[: x.size]
    return (1 - mix) * x + mix * wet


mix = (drone()
       + bell(2.6, 523.25, 0.35, 4.0) + bell(2.9, 784.0, 0.18, 3.0)          # eye awakens
       + swell(5.5, 2.8, 0.9) + pluck(8.35, 98.0, 0.55)                       # relief comes alive, bow released
       + impact(11.5, 1.2) + bell(11.5, 293.66, 0.45, 5.0))                   # title
left, right = reverb(mix), reverb(np.roll(mix, 240))                          # small stereo spread
stereo = np.stack([left, right], 1)
stereo *= 10 ** (-1 / 20) / np.abs(stereo).max()                              # peak -1 dBFS
fade = np.clip(t / 0.05, 0, 1) * np.clip((DUR - t) / 0.4, 0, 1)
stereo *= fade[:, None]
pcm = (stereo * 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote", sys.argv[1], f"{DUR:.1f}s")
