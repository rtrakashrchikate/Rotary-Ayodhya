// 30 s vertical teaser v1 (4 Dec 2026), cut from the open-source benchmark outputs only (Apache-2.0 models on
// Modal: Z-Image, Qwen-Image-Edit, Wan 2.2). Structure learned from big-film teasers (short lines over darkness,
// slow gold pushes, a quickening montage, then the title); no footage, frame, design or title treatment from any
// film is used. Marathi lines come from typography/strings.mr.json (linted before render).
// Media are conformed into public/teaser/ by teaser/studio/proof/assemble_teaser.sh; git-ignored (public repo).
import React from "react";
import {
  AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, random, staticFile, useCurrentFrame,
} from "remotion";
import strings from "../../../typography/strings.mr.json";

const FPS = 24;
const s = (sec: number) => Math.round(sec * FPS);
const GOLD = "#E8C27A";
const T = Object.fromEntries((strings as { id: string; text: string }[]).map((x) => [x.id, x.text]));
const fontCss = `@font-face{font-family:Tiro;src:url(${staticFile("fonts/TiroDevanagariMarathi-Regular.ttf")})}`;

const fade = (f: number, len: number, inS = 0.25, outS = 0.25) =>
  interpolate(f, [0, s(inS), s(len) - s(outS), s(len)], [0, 1, 1, 0], {
    extrapolateLeft: "clamp", extrapolateRight: "clamp",
  });

const fill: React.CSSProperties = { width: "100%", height: "100%", objectFit: "cover" };

const Clip: React.FC<{ src: string; len: number; zoom?: [number, number]; inS?: number; outS?: number }> = ({
  src, len, zoom = [1.0, 1.05], inS = 0.25, outS = 0.25,
}) => {
  const f = useCurrentFrame();
  const sc = interpolate(f, [0, s(len)], zoom);
  return (
    <AbsoluteFill style={{ opacity: fade(f, len, inS, outS) }}>
      <OffthreadVideo src={staticFile(src)} muted style={{ ...fill, transform: `scale(${sc})` }} />
    </AbsoluteFill>
  );
};

// a still with a slow camera move: zoom and a vertical drift (in % of frame)
const Still: React.FC<{ src: string; len: number; zoom: [number, number]; drift?: [number, number];
  inS?: number; outS?: number }> = ({ src, len, zoom, drift = [0, 0], inS = 0.2, outS = 0.2 }) => {
  const f = useCurrentFrame();
  const sc = interpolate(f, [0, s(len)], zoom);
  const y = interpolate(f, [0, s(len)], drift);
  return (
    <AbsoluteFill style={{ opacity: fade(f, len, inS, outS) }}>
      <Img src={staticFile(src)} style={{ ...fill, transform: `scale(${sc}) translateY(${y}%)` }} />
    </AbsoluteFill>
  );
};

// gold relief turning into the real river: a dissolve led by a band of light sweeping down the frame
const GoldToReal: React.FC<{ gold: string; real: string; len: number; at: number }> = ({ gold, real, len, at }) => {
  const f = useCurrentFrame();
  const sc = interpolate(f, [0, s(len)], [1.12, 1.0]);
  const p = interpolate(f, [s(at), s(at + 1.1)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const band = -20 + p * 140;
  return (
    <AbsoluteFill style={{ opacity: fade(f, len) }}>
      <Img src={staticFile(gold)} style={{ ...fill, transform: `scale(${sc})` }} />
      <AbsoluteFill style={{
        WebkitMaskImage: `linear-gradient(180deg, black ${band - 20}%, transparent ${band}%)`,
        maskImage: `linear-gradient(180deg, black ${band - 20}%, transparent ${band}%)`,
      }}>
        <Img src={staticFile(real)} style={{ ...fill, transform: `scale(${sc})` }} />
      </AbsoluteFill>
      <AbsoluteFill style={{
        background: `linear-gradient(180deg, transparent ${band - 14}%, rgba(255,214,150,${0.55 * Math.sin(p * Math.PI)}) ${band - 4}%, transparent ${band + 4}%)`,
        mixBlendMode: "screen",
      }} />
    </AbsoluteFill>
  );
};

const Line: React.FC<{ text: string; len: number; size?: number; top?: string }> = ({ text, len, size = 88, top = "70%" }) => {
  const f = useCurrentFrame();
  const o = fade(f, len, 0.5, 0.4);
  const rise = interpolate(f, [0, s(1.0)], [18, 0], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: `calc(${top} - 90px)`, width: "100%", height: 320, opacity: o * 0.75,
        background: "linear-gradient(180deg, transparent, rgba(0,0,0,0.6) 40%, rgba(0,0,0,0.6) 60%, transparent)" }} />
      <div style={{
        position: "absolute", top, width: "88%", textAlign: "center", fontFamily: "Tiro", fontSize: size,
        lineHeight: 1.35, color: "#F6E7C4", opacity: o, transform: `translateY(${rise}px)`,
        textShadow: "0 2px 18px rgba(0,0,0,0.95), 0 0 34px rgba(232,194,122,0.35)",
      }}>{text}</div>
    </AbsoluteFill>
  );
};

// drifting embers / gold dust over the whole film
const Dust: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {new Array(46).fill(0).map((_, i) => {
        const x = random(`x${i}`) * 1080;
        const speed = 0.6 + random(`v${i}`) * 1.6;
        const y = 1920 - ((f * speed * 2 + random(`y${i}`) * 1920) % 2000);
        const r = 1.5 + random(`r${i}`) * 3.5;
        const tw = 0.35 + 0.65 * Math.abs(Math.sin(f / (9 + i % 7) + i));
        return <div key={i} style={{ position: "absolute", left: x + 30 * Math.sin(f / 40 + i), top: y, width: r,
          height: r, borderRadius: r, background: "#FFD58A", opacity: 0.55 * tw, filter: "blur(0.6px)",
          boxShadow: "0 0 8px #FFB347" }} />;
      })}
    </AbsoluteFill>
  );
};

const Title: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const o = fade(f, len, 0.15, 0.3);
  const glow = interpolate(f, [0, s(0.5), s(1.6)], [1.6, 0.9, 0.55], { extrapolateRight: "clamp" });
  const sc = interpolate(f, [0, s(len)], [1.08, 1.0]);
  const sub = interpolate(f, [s(0.8), s(1.4)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #4a2d0a 0%, #120a04 55%, #000 100%)",
      alignItems: "center", justifyContent: "center", opacity: o }}>
      <div style={{ fontFamily: "Tiro", fontSize: 260, color: GOLD, transform: `scale(${sc})`, lineHeight: 1.2,
        textShadow: `0 0 ${50 * glow}px rgba(255,200,120,${0.7 * glow}), 0 4px 10px rgba(0,0,0,0.8)` }}>{T.title}</div>
      <div style={{ fontFamily: "Tiro", fontSize: 92, color: "#F3E3C0", opacity: sub, marginTop: 6 }}>{T.genre}</div>
      <div style={{ fontFamily: "Tiro", fontSize: 54, color: "#CBB48A", opacity: sub, marginTop: 70 }}>{T.tagline}</div>
    </AbsoluteFill>
  );
};

const Info: React.FC<{ len: number; bg: string }> = ({ len, bg }) => {
  const f = useCurrentFrame();
  const a = (t: number) => interpolate(f, [s(t), s(t + 0.5)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const out = interpolate(f, [s(len) - s(0.6), s(len)], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const sc = interpolate(f, [0, s(len)], [1.15, 1.05]);
  const txt = (size: number, color: string): React.CSSProperties => ({ fontFamily: "Tiro", fontSize: size, color,
    textAlign: "center", lineHeight: 1.35, textShadow: "0 2px 14px rgba(0,0,0,0.9)" });
  return (
    <AbsoluteFill style={{ opacity: out, background: "#000" }}>
      <Img src={staticFile(bg)} style={{ ...fill, transform: `scale(${sc})`, filter: "blur(10px) brightness(0.32)" }} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", padding: "0 70px" }}>
        <div style={{ ...txt(108, GOLD), opacity: a(0) }}>{T.hook}</div>
        <div style={{ width: 380, height: 2, background: GOLD, opacity: 0.6 * a(0.4), margin: "44px 0" }} />
        <div style={{ ...txt(74, "#F6E7C4"), opacity: a(0.5) }}>{T.dates}</div>
        <div style={{ ...txt(56, "#E9D6AE"), opacity: a(0.8), marginTop: 18 }}>{T.venue}</div>
        <div style={{ ...txt(42, "#CBB48A"), opacity: a(1.4), marginTop: 120 }}>{T.presenter}</div>
        <div style={{ ...txt(38, "#B49C74"), opacity: a(1.7), marginTop: 14 }}>{T.company}</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Vignette: React.FC = () => (
  <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(0,0,0,0.55) 100%)",
    pointerEvents: "none" }} />
);

// [component, start s, length s]
export const Teaser30: React.FC = () => {
  const P = "teaser/";
  const seq: [React.ReactNode, number, number][] = [
    [<Clip src={P + "wall.mp4"} len={4.0} zoom={[1.0, 1.06]} inS={0.8} />, 0, 4.0],
    [<Line text={T.journey.split("…")[0] + "…"} len={2.6} />, 0.9, 2.6],
    [<GoldToReal gold={P + "sarayu_gold.png"} real={P + "sarayu_real.png"} len={3.5} at={1.1} />, 3.75, 3.5],
    [<Line text={T.journey.split("…")[1].trim() + "…"} len={2.6} />, 4.2, 2.6],
    [<Clip src={P + "eye.mp4"} len={3.25} zoom={[1.0, 1.08]} />, 7.0, 3.25],
    [<Clip src={P + "relief.mp4"} len={3.75} zoom={[1.02, 1.08]} />, 10.0, 3.75],
    [<Still src={P + "ram_terrace.png"} len={2.75} zoom={[1.18, 1.06]} drift={[3, 0]} />, 13.5, 2.75],
    [<Line text={T.tagline} len={2.3} size={70} top="76%" />, 13.8, 2.3],
    [<Clip src={P + "river.mp4"} len={2.75} zoom={[1.0, 1.04]} />, 16.0, 2.75],
    // quickening montage, cut on the drum hits
    [<Still src={P + "wall1.png"} len={0.8} zoom={[1.25, 1.12]} inS={0.04} outS={0.04} />, 18.5, 0.8],
    [<Still src={P + "ram_back4.png"} len={0.75} zoom={[1.05, 1.15]} inS={0.04} outS={0.04} />, 19.25, 0.8],
    [<Still src={P + "eye_gold.png"} len={0.65} zoom={[1.3, 1.5]} inS={0.04} outS={0.04} />, 20.0, 0.65],
    [<Clip src={P + "ram.mp4"} len={1.9} zoom={[1.06, 1.14]} inS={0.04} outS={0.3} />, 20.6, 1.9],
    [<Title len={3.6} />, 22.7, 3.6],
    [<Info len={3.9} bg={P + "wall1.png"} />, 26.1, 3.9],
  ];
  return (
    <AbsoluteFill style={{ background: "black" }}>
      <style>{fontCss}</style>
      {seq.map(([node, start, len], i) => (
        <Sequence key={i} from={s(start)} durationInFrames={s(len)}>{node}</Sequence>
      ))}
      <Vignette />
      <Sequence from={0} durationInFrames={s(22.6)}><Dust /></Sequence>
      <Audio src={staticFile(P + "sound.wav")} />
    </AbsoluteFill>
  );
};
