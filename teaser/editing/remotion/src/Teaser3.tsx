// Teaser v3 (4 Dec 2026), 45 s vertical: a title-sequence teaser. A hard 1.7 s hook; credits and premise lines
// over the play's own stage footage turned to living gold relief (our स्वर्णशिल्प concept); the gold comes alive
// into colour; a drum montage; true silence; the production's own अयोध्या title and sun mark re-lit as extruded
// gold; dates. Footage only from teaser/reference-video (rv06, rv03 title art). Structure follows big-film title
// sequences in general; no footage, frame, design or title treatment from any film is used.
// Shots: teaser/studio/proof/conform_t3.sh. Score: make_t3_sound.py. Credits: EVENT_FACTS.md §2 (confirmed).
import React from "react";
import { AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, random, staticFile, useCurrentFrame, Easing } from "remotion";
import { CineText, Embers, Flare, Flash, GOLD_FILL, clamp, fontCss, s } from "./Teaser45";

const P = "t3/";
const full: React.CSSProperties = { width: "100%", height: "100%", objectFit: "cover" };

const Vid: React.FC<{ src: string; len: number; zoom?: [number, number]; fadeIn?: number; fadeOut?: number; origin?: string }> = ({
  src, len, zoom = [1.0, 1.06], fadeIn = 0, fadeOut = 0, origin = "50% 50%",
}) => {
  const f = useCurrentFrame();
  const o = Math.min(fadeIn ? interpolate(f, [0, s(fadeIn)], [0, 1], clamp) : 1,
    fadeOut ? interpolate(f, [s(len) - s(fadeOut), s(len)], [1, 0], clamp) : 1);
  const sc = interpolate(f, [0, s(len)], zoom, { easing: Easing.out(Easing.quad) });
  return (
    <AbsoluteFill style={{ opacity: o, overflow: "hidden" }}>
      <OffthreadVideo src={staticFile(src)} muted style={{ ...full, transform: `scale(${sc})`, transformOrigin: origin }} />
    </AbsoluteFill>
  );
};

// living gold: the gold-treated shot, a slow metal sheen crossing it, and a dark floor for the credit
const GoldShot: React.FC<{ src: string; len: number; zoom?: [number, number]; origin?: string }> = ({ src, len, zoom = [1.12, 1.0], origin }) => {
  const f = useCurrentFrame();
  const sweep = interpolate(f, [0, s(len)], [-60, 160]);
  return (
    <AbsoluteFill>
      <Vid src={src} len={len} zoom={zoom} fadeIn={0.5} fadeOut={0.5} origin={origin} />
      <AbsoluteFill style={{ mixBlendMode: "screen", opacity: 0.45,
        background: `linear-gradient(115deg, transparent ${sweep - 18}%, rgba(255,226,160,0.55) ${sweep}%, transparent ${sweep + 18}%)` }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,0.35) 0%, transparent 25%, transparent 50%, rgba(0,0,0,0.85) 82%, #000 100%)" }} />
    </AbsoluteFill>
  );
};

// the gold relief comes alive: colour wipes in behind a travelling band of light
const GoldToLife: React.FC<{ len: number; at: number }> = ({ len, at }) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [s(at), s(at + 1.0)], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const edge = -30 + p * 160;
  const m = `linear-gradient(160deg, black ${edge - 25}%, transparent ${edge}%)`;
  return (
    <AbsoluteFill>
      <Vid src={P + "l_gold.mp4"} len={len} zoom={[1.15, 1.0]} fadeIn={0.4} />
      <AbsoluteFill style={{ WebkitMaskImage: m, maskImage: m }}>
        <Vid src={P + "l_col.mp4"} len={len} zoom={[1.15, 1.0]} />
      </AbsoluteFill>
      <AbsoluteFill style={{ mixBlendMode: "screen", opacity: Math.sin(p * Math.PI),
        background: `linear-gradient(160deg, transparent ${edge - 32}%, rgba(255,214,140,0.95) ${edge - 12}%, transparent ${edge + 4}%)` }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 45%, rgba(0,0,0,0.8) 85%)" }} />
    </AbsoluteFill>
  );
};

// credit: a small tracked label and a large name, both burning in out of blur with the gold sheen
const Credit: React.FC<{ label?: string; name: string; len: number; y?: number; labelBelow?: boolean; size?: number }> = ({
  label, name, len, y = 1380, labelBelow, size = 92,
}) => (
  <AbsoluteFill>
    {label && !labelBelow ? <CineText text={label} len={len} y={y - 70} size={40} weight={400} track={0.25} flare={false} /> : null}
    <Sequence from={s(0.25)}><CineText text={name} len={len - 0.25} y={y} size={size} weight={700} track={0.08} stagger={0.03} /></Sequence>
    {label && labelBelow ? <Sequence from={s(0.6)}><CineText text={label} len={len - 0.6} y={y + size * 1.4 * name.split("\n").length} size={40} weight={400} track={0.25} flare={false} /></Sequence> : null}
  </AbsoluteFill>
);

// the production's calligraphic title and sun, re-lit as extruded gold
const mask = (file: string): React.CSSProperties => ({
  WebkitMaskImage: `url(${staticFile(P + file)})`, maskImage: `url(${staticFile(P + file)})`,
  WebkitMaskSize: "100% 100%", maskSize: "100% 100%",
});
const Title: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const reveal = interpolate(f, [s(0.4), s(1.6)], [0, 112], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const heat = interpolate(f, [s(0.4), s(1.0), s(2.6)], [1, 0.7, 0], clamp);
  const sc = interpolate(f, [0, s(len)], [1.12, 1.0], { easing: Easing.out(Easing.quad) });
  const sunIn = interpolate(f, [0, s(1.2)], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const out = interpolate(f, [s(len) - s(0.5), s(len)], [1, 0], clamp);
  const W = 1000, H = Math.round(1000 * 1200 / 3120), cy = 780;
  const sheen = `${110 - ((f * 2.4) % 220)}% 50%`;
  return (
    <AbsoluteFill style={{ opacity: out, background: "radial-gradient(circle at 50% 41%, #3b1c05 0%, #120802 48%, #000 80%)" }}>
      {/* sun mark, slowly turning */}
      <div style={{ position: "absolute", left: 540 - 420, top: cy - 420, width: 840, height: 840, opacity: 0.55 * sunIn,
        transform: `rotate(${f * 0.25}deg) scale(${0.7 + 0.3 * sunIn})`,
        filter: "drop-shadow(0 0 40px rgba(255,140,40,0.7))" }}>
        <div style={{ ...mask("sun_mask.png"), position: "absolute", inset: 0,
          background: "radial-gradient(circle, #fff1c4 0%, #e9a640 45%, #8a4a10 100%)" }} />
      </div>
      <Embers n={70} strength={1.1} />
      {/* extruded title: dark bronze layers below, gold face on top, a white-hot burn-in that cools */}
      <div style={{ position: "absolute", left: (1080 - W) / 2, top: cy - H / 2, width: W, height: H,
        transform: `scale(${sc})`, clipPath: `inset(-10% ${100 - reveal}% -10% -5%)`,
        filter: `drop-shadow(0 0 ${24 + 50 * heat}px rgba(255,${150 + 90 * heat},70,0.85)) drop-shadow(0 14px 14px rgba(0,0,0,0.95))` }}>
        {new Array(9).fill(0).map((_, i) => (
          <div key={i} style={{ ...mask("logo_mask.png"), position: "absolute", inset: 0,
            transform: `translate(${(9 - i) * 0.6}px, ${(9 - i) * 1.6}px)`, background: i < 4 ? "#2a1504" : "#5a3410" }} />
        ))}
        <div style={{ ...mask("logo_mask.png"), position: "absolute", inset: 0, backgroundImage: GOLD_FILL,
          backgroundSize: "260% 100%", backgroundPosition: sheen }} />
        <div style={{ ...mask("logo_mask.png"), position: "absolute", inset: 0, transform: "translateY(-2px)",
          background: "linear-gradient(180deg, rgba(255,250,230,0.55), transparent 35%)", mixBlendMode: "screen" }} />
        <div style={{ ...mask("logo_mask.png"), position: "absolute", inset: 0, background: "#fff6e0", opacity: heat }} />
      </div>
      <Sequence from={s(0.45)}><Flare y={cy} at={0} len={1.9} /></Sequence>
      <Sequence from={s(1.9)}><CineText text="MAHANATYA" len={len - 1.9} y={cy + 230} size={104} weight={900} track={0.42} flare={false} /></Sequence>
      <Sequence from={s(2.7)}><CineText text="भारतवर्षातील अलौकिक धर्मयुद्ध" len={len - 2.7} y={cy + 400} size={74} font="tiro" flare={false} /></Sequence>
    </AbsoluteFill>
  );
};

const End: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const bg = interpolate(f, [0, s(0.8)], [0, 1], clamp);
  const line = interpolate(f, [s(1.3), s(2.0)], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill style={{ opacity: bg, background: "radial-gradient(circle at 50% 38%, #3a1c05 0%, #0e0602 55%, #000 90%)" }} />
      <Embers n={50} strength={0.9} />
      <CineText text="पुणेकरांनो, सज्ज व्हा!" len={len} y={330} size={110} font="tiro" />
      <Sequence from={s(0.5)}><CineText text={"28 & 29\nJANUARY"} len={len - 0.5} y={600} size={150} weight={900} track={0.04} /></Sequence>
      <Sequence from={s(0.9)}><CineText text="2027" len={len - 0.9} y={985} size={130} font="deco" track={0.3} flare={false} /></Sequence>
      <Sequence from={s(1.2)}><CineText text={"GANESH KALA KRIDA MANCH\nSWARGATE · PUNE"} len={len - 1.2} y={1185} size={56} weight={700} track={0.1} flare={false} /></Sequence>
      <div style={{ position: "absolute", top: 1365, left: 540 - 260 * line, width: 520 * line, height: 2,
        background: "linear-gradient(90deg, transparent, #e9bd5c, transparent)" }} />
      <Sequence from={s(1.6)}><CineText text={"ROTARY CLUB OF\nPUNE DECCAN GYMKHANA"} len={len - 1.6} y={1410} size={48} weight={700} track={0.08} flare={false} /></Sequence>
      <Sequence from={s(2.1)}><CineText text={"IN SUPPORT OF BREATHING HOPE\nGIFT OF LIFE · ROTARY HAPPY SCHOOL"} len={len - 2.1} y={1570} size={40} weight={400} track={0.06} flare={false} stagger={0.012} /></Sequence>
    </AbsoluteFill>
  );
};

const HITS = [0, 0.45, 0.9, 1.35, 26.0, 32.4, 39.6];
const shake = (f: number) => {
  let dx = 0, dy = 0;
  for (const h of HITS) {
    const k = f - s(h);
    if (k >= 0 && k < 9) {
      const a = (h < 2 ? 10 : 16) * Math.exp(-k / 2.6);
      dx += a * (random(`x${f}`) - 0.5) * 2; dy += a * (random(`y${f}`) - 0.5) * 2;
    }
  }
  return `translate(${dx}px, ${dy}px)`;
};

// [node, start s, length s]
export const Teaser3: React.FC = () => {
  const f = useCurrentFrame();
  const G = (n: number) => P + `g${n}.mp4`;
  const seq: [React.ReactNode, number, number][] = [
    // hook
    [<Vid src={P + "h1.mp4"} len={0.45} zoom={[1.2, 1.1]} />, 0, 0.45],
    [<Vid src={P + "h2.mp4"} len={0.45} zoom={[1.15, 1.05]} />, 0.45, 0.45],
    [<Vid src={P + "h3.mp4"} len={0.45} zoom={[1.2, 1.1]} />, 0.9, 0.45],
    [<Vid src={P + "h4.mp4"} len={0.55} zoom={[1.1, 1.25]} fadeOut={0.25} />, 1.35, 0.55],
    ...[0, 0.45, 0.9, 1.35].map((t): [React.ReactNode, number, number] => [<Flash len={0.18} />, t, 0.2]),
    // credits on living gold
    [<GoldShot src={G(1)} len={4.0} />, 2.3, 4.0],
    [<Credit label="ORGANISED BY" name={"ROTARY CLUB OF\nPUNE DECCAN GYMKHANA"} len={3.6} y={1330} size={80} />, 2.55, 3.6],
    [<GoldShot src={G(2)} len={3.7} zoom={[1.0, 1.1]} />, 6.3, 3.7],
    [<Credit label="PRESENTS" labelBelow name={"SINDHUSANKALPA\nENTERTAINMENT"} len={3.3} y={1300} size={86} />, 6.55, 3.3],
    [<GoldShot src={G(3)} len={3.7} />, 10.0, 3.7],
    [<CineText text={"TWO\nDEEPOTSAVS"} len={3.3} y={1240} size={150} weight={900} track={0.06} />, 10.25, 3.3],
    [<GoldShot src={G(4)} len={3.7} zoom={[1.16, 1.26]} origin="50% 90%" />, 13.7, 3.7],
    [<CineText text={"A JOURNEY\nACROSS CENTURIES"} len={3.3} y={1290} size={110} weight={900} track={0.04} />, 13.95, 3.3],
    [<GoldShot src={G(5)} len={3.7} />, 17.4, 3.7],
    [<Credit label="WRITTEN & DIRECTED BY" name={"KEDAR\nANAND DESAI"} len={3.3} y={1330} size={100} />, 17.65, 3.3],
    [<GoldShot src={G(6)} len={3.7} zoom={[1.0, 1.12]} />, 21.1, 3.7],
    [<Credit label="PRODUCED BY" name={"PRANAY\nPRABHAKAR TELI"} len={3.3} y={1330} size={100} />, 21.35, 3.3],
    // the gold comes alive
    [<GoldToLife len={3.6} at={1.2} />, 24.8, 3.6],
    [<Flash len={0.3} color="#ffe0a8" />, 26.0, 0.3],
    [<CineText text={"THE DIVINE WAR\nOF DHARMA"} len={2.3} y={1300} size={130} weight={900} track={0.03} stagger={0.025} />, 26.1, 2.3],
    // drum montage, colour
    [<Vid src={P + "m1.mp4"} len={0.6} zoom={[1.25, 1.1]} />, 28.4, 0.6],
    [<Vid src={P + "m2.mp4"} len={0.55} zoom={[1.18, 1.3]} origin="50% 90%" />, 29.0, 0.55],
    [<Vid src={P + "m3.mp4"} len={0.55} zoom={[1.2, 1.1]} />, 29.55, 0.55],
    [<Vid src={P + "m4.mp4"} len={0.55} zoom={[1.1, 1.25]} />, 30.1, 0.55],
    [<Vid src={P + "m5.mp4"} len={0.55} zoom={[1.25, 1.12]} />, 30.65, 0.55],
    [<Vid src={P + "m6.mp4"} len={0.6} zoom={[1.1, 1.3]} />, 31.2, 0.6],
    // 31.8-32.4: black and silent
    [<Flash len={0.45} />, 32.4, 0.45],
    [<Title len={7.2} />, 32.4, 7.2],
    [<Flash len={0.3} color="#ffe2b0" />, 39.6, 0.3],
    [<End len={5.4} />, 39.6, 5.4],
  ];
  const fadeOut = interpolate(f, [s(44.3), s(45)], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ background: "black" }}>
      <style>{fontCss}</style>
      <AbsoluteFill style={{ transform: shake(f), opacity: fadeOut }}>
        {seq.map(([node, start, len], i) => (
          <Sequence key={i} from={s(start)} durationInFrames={s(len)}>{node}</Sequence>
        ))}
        <Sequence from={s(2.3)} durationInFrames={s(22.5)}><Embers n={30} strength={0.6} /></Sequence>
      </AbsoluteFill>
      <Audio src={staticFile(P + "sound.wav")} />
    </AbsoluteFill>
  );
};
