"""Original score for the 30 s teaser (Teaser30), synthesised in code: no samples, no licensed music.
Tanpura-like drone on Sa and Pa throughout; a bell as the gold river turns to water and as the eye awakens; a swell
and a bowstring release as the relief comes alive; a low drum pulse from the tagline that quickens through the
montage; a silence, then a deep impact and bell under the title; a last bell under the dates.
    python3 -I teaser/studio/proof/make_teaser_sound.py out.wav
Hit times follow the cut in teaser/editing/remotion/src/Teaser30.tsx."""
import sys
import wave

import numpy as np

SR, DUR = 48000, 30.0
t = np.arange(int(SR * DUR)) / SR
rng = np.random.default_rng(11)


def env(start, attack, decay):
    e = np.zeros_like(t)
    on = t >= start
    x = t[on] - start
    e[on] = np.minimum(1, x / max(attack, 1e-3)) * np.exp(-x / decay)
    return e


def drone():
    out = np.zeros_like(t)
    for f0, gain in [(73.42, 1.0), (110.0, 0.6), (146.83, 0.35)]:          # Sa (D2), Pa, upper Sa
        voice = np.zeros_like(t)
        for k in range(1, 14):
            beat = 1 + 0.35 * np.sin(2 * np.pi * (0.13 * k) * t + k)          # slow jawari-like shimmer
            voice += beat * np.sin(2 * np.pi * f0 * k * t + rng.uniform(0, 6)) / k ** 1.1
        out += gain * np.tanh(1.6 * voice) * 0.25
    shape = np.interp(t, [0, 3, 13, 22.4, 22.6, 22.7, 26, 29, 30], [0, .5, .65, 1, .15, .9, .8, .5, 0])
    return out * shape


def bell(start, f, gain, decay=3.0):
    partials = [(1, 1), (2.76, 0.5), (5.4, 0.25), (8.93, 0.12), (0.5, 0.4)]
    return gain * sum(g * np.sin(2 * np.pi * f * r * t) * env(start, 0.004, decay / (1 + r / 3)) for r, g in partials)


def swell(start, length, gain):
    low = np.convolve(rng.normal(0, 1, t.size), np.ones(400) / 400, mode="same")
    x = np.clip((t - start) / length, 0, 1)
    return gain * low * x ** 2 * (t < start + length + 0.2)


def pluck(start, f, gain, decay=1.2):
    n, period = int(SR * 2.5), int(SR / f)
    buf = rng.uniform(-1, 1, period)
    out = np.zeros(n)
    for i in range(n):                                                      # Karplus-Strong string
        out[i] = buf[i % period]
        buf[i % period] = 0.996 * 0.5 * (buf[i % period] + buf[(i + 1) % period])
    s = np.zeros_like(t)
    i0 = int(start * SR)
    s[i0:i0 + n] = out[: t.size - i0]
    return gain * s * env(start, 0.001, decay)


def drum(start, gain, f_hi=110, f_lo=52, decay=0.35):
    """Low barrel-drum hit: pitch-dropping body plus a short skin slap."""
    x = np.clip(t - start, 0, None)
    f = f_lo + (f_hi - f_lo) * np.exp(-x * 18)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(start, 0.002, decay)
    slap = np.convolve(rng.normal(0, 1, t.size), np.ones(6) / 6, mode="same") * env(start, 0.0005, 0.03)
    return gain * (body + 0.35 * slap)


def impact(start, gain):
    x = np.clip(t - start, 0, None)
    f = 55 * np.exp(-x * 1.5) + 32
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(start, 0.005, 1.6)
    crack = rng.normal(0, 1, t.size) * env(start, 0.001, 0.08)
    return gain * (body + 0.3 * crack)


def reverse_swell(end, length, gain):
    """Reversed-cymbal style rise into a hit."""
    noise = rng.normal(0, 1, t.size)
    hp = noise - np.convolve(noise, np.ones(30) / 30, mode="same")
    x = np.clip((t - (end - length)) / length, 0, 1) * (t < end)
    return gain * hp * x ** 3


# drum pattern: a slow pulse from the tagline, doubling through the montage, stopping dead before the title
hits = list(np.arange(13.5, 18.5, 0.625)) + [18.5, 18.875, 19.25, 19.625, 20.0, 20.3, 20.6, 20.9, 21.2,
                                              21.5, 21.725, 21.95, 22.1, 22.25, 22.4]
drums = sum(drum(h, 0.5 + 0.5 * (h - 13.5) / 9) for h in hits)
mix = (drone()
       + swell(0.0, 3.5, 0.5)
       + bell(4.85, 392.0, 0.30, 4.0)                                         # gold river turns to water
       + bell(7.6, 523.25, 0.35, 4.0) + bell(7.9, 784.0, 0.18, 3.0)          # eye awakens
       + swell(10.0, 2.8, 0.9) + pluck(12.85, 98.0, 0.55)                    # relief comes alive, bow released
       + drums
       + reverse_swell(22.4, 2.0, 0.25)
       + impact(22.7, 1.4) + bell(22.7, 293.66, 0.5, 6.0)                    # title
       + bell(26.1, 440.0, 0.25, 5.0) + drum(26.1, 0.8, 90, 45, 0.8))        # dates
left, right = mix, np.roll(mix, 240)


def reverb(x, seconds=2.4, mix_=0.28):
    n = int(SR * seconds)
    ir = rng.normal(0, 1, n) * np.exp(-np.arange(n) / (SR * seconds / 6))
    ir /= np.sqrt((ir ** 2).sum())
    size = 1 << int(np.ceil(np.log2(x.size + n)))
    wet = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[: x.size]
    return (1 - mix_) * x + mix_ * wet


stereo = np.stack([reverb(left), reverb(right)], 1)
stereo = np.tanh(1.2 * stereo / np.abs(stereo).max()) / np.tanh(1.2)         # gentle saturation, peak 1.0
stereo *= 10 ** (-3 / 20)
stereo *= (np.clip(t / 0.05, 0, 1) * np.clip((DUR - t) / 0.6, 0, 1))[:, None]
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((stereo * 32767).astype("<i2").tobytes())
print("wrote", sys.argv[1], f"{DUR:.1f}s")
