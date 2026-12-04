// 45 s vertical teaser v2 (4 Dec 2026), cut only from the production's own footage (teaser/reference-video:
// rv06 stage promo, rv02 curtain call, rv04 club teaser) and its own calligraphic title (rv03), lifted as a mask
// and re-lit in gold. No footage, frame, design or title treatment from any film is used. English set in Cinzel
// (SIL OFL), Marathi in Tiro Devanagari Marathi, all with animated light, blur reveals, flares and embers.
// Shots are conformed by teaser/studio/proof/conform_t45.sh; the score by make_t45_sound.py.
import React from "react";
import {
  AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, random, staticFile, useCurrentFrame, Easing,
} from "remotion";

const FPS = 24;
export const s = (sec: number) => Math.round(sec * FPS);
export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const P = "t45/";
const BAR = 199; // letterbox bars: 1920 - 1522 = 398
export const fontCss = `
@font-face{font-family:Cinzel;font-weight:400;src:url(${staticFile("fonts/cinzel-latin-400-normal.woff2")})}
@font-face{font-family:Cinzel;font-weight:700;src:url(${staticFile("fonts/cinzel-latin-700-normal.woff2")})}
@font-face{font-family:Cinzel;font-weight:900;src:url(${staticFile("fonts/cinzel-latin-900-normal.woff2")})}
@font-face{font-family:CinzelDeco;font-weight:700;src:url(${staticFile("fonts/cinzel-decorative-latin-700-normal.woff2")})}
@font-face{font-family:Tiro;src:url(${staticFile("fonts/TiroDevanagariMarathi-Regular.ttf")})}`;

// molten gold: dark bronze, bright highlight band, pale gold
export const GOLD_FILL = "linear-gradient(100deg, #6b4513 0%, #b7802a 22%, #f7e3a1 38%, #fff8e1 44%, #e9bd5c 52%, #a86f1e 70%, #f2d27c 86%, #7a4f16 100%)";
export const goldText = (f: number, speed = 1): React.CSSProperties => ({
  backgroundImage: GOLD_FILL, backgroundSize: "300% 100%",
  backgroundPosition: `${100 - ((f * 1.6 * speed) % 200)}% 50%`,
  WebkitBackgroundClip: "text", backgroundClip: "text", color: "transparent", WebkitTextFillColor: "transparent",
});

// ------------------------------------------------------------------ picture
const Shot: React.FC<{ src: string; len: number; zoom?: [number, number]; x?: [number, number]; hard?: boolean }> = ({
  src, len, zoom = [1.0, 1.06], x = [0, 0], hard,
}) => {
  const f = useCurrentFrame();
  const k = hard ? 0.04 : 0.2;
  const o = interpolate(f, [0, s(k), s(len) - s(k), s(len)], [0, 1, 1, hard ? 1 : 0], clamp);
  const sc = interpolate(f, [0, s(len)], zoom, { easing: Easing.out(Easing.quad) });
  const tx = interpolate(f, [0, s(len)], x);
  return (
    <AbsoluteFill style={{ opacity: o }}>
      <div style={{ position: "absolute", top: BAR, left: 0, width: 1080, height: 1522, overflow: "hidden" }}>
        <OffthreadVideo src={staticFile(src)} muted
          style={{ width: "100%", height: "100%", transform: `scale(${sc}) translateX(${tx}%)` }} />
      </div>
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ effects
export const Embers: React.FC<{ n?: number; strength?: number }> = ({ n = 60, strength = 1 }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: "none", mixBlendMode: "screen" }}>
      {new Array(n).fill(0).map((_, i) => {
        const sp = 1.5 + random(`v${i}`) * 4;
        const y = 1920 - ((f * sp + random(`y${i}`) * 2100) % 2100);
        const x = random(`x${i}`) * 1080 + 40 * Math.sin(f / (25 + (i % 9)) + i);
        const r = 2 + random(`r${i}`) * 5;
        const tw = 0.3 + 0.7 * Math.abs(Math.sin(f / (6 + (i % 5)) + i));
        return <div key={i} style={{ position: "absolute", left: x, top: y, width: r, height: r, borderRadius: r,
          background: i % 4 ? "#ffb347" : "#fff0c0", opacity: strength * 0.8 * tw,
          boxShadow: `0 0 ${6 + r * 2}px ${r}px rgba(255,140,40,0.6)` }} />;
      })}
    </AbsoluteFill>
  );
};

// anamorphic lens flare streak across a reveal
export const Flare: React.FC<{ y: number; at?: number; len?: number }> = ({ y, at = 0, len = 1.4 }) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [s(at), s(at + 0.25), s(at + len)], [0, 1, 0], clamp);
  const w = interpolate(f, [s(at), s(at + len)], [200, 1400], clamp);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", mixBlendMode: "screen" }}>
      <div style={{ position: "absolute", top: y - 3, left: 540 - w / 2, width: w, height: 6, opacity: p,
        background: "linear-gradient(90deg, transparent, rgba(255,190,110,0.9) 30%, #fff 50%, rgba(255,190,110,0.9) 70%, transparent)",
        filter: "blur(2px)", boxShadow: "0 0 40px 12px rgba(255,160,60,0.55)" }} />
      <div style={{ position: "absolute", top: y - 90, left: 540 - 90, width: 180, height: 180, borderRadius: 180,
        opacity: p * 0.8, background: "radial-gradient(circle, rgba(255,240,200,0.9), rgba(255,150,50,0.25) 40%, transparent 70%)" }} />
    </AbsoluteFill>
  );
};

export const Flash: React.FC<{ len?: number; color?: string }> = ({ len = 0.35, color = "#fff4dc" }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ background: color, opacity: interpolate(f, [0, s(len)], [0.9, 0], clamp) }} />;
};

// a line of text that burns in letter by letter out of blur, carries a travelling gold sheen, then dissolves
export const CineText: React.FC<{
  text: string; len: number; y: number; size?: number; font?: "cinzel" | "deco" | "tiro"; track?: number;
  weight?: number; stagger?: number; flare?: boolean;
}> = ({ text, len, y, size = 92, font = "cinzel", track = 0.12, weight = 700, stagger = 0.045, flare = true }) => {
  const f = useCurrentFrame();
  const fam = font === "tiro" ? "Tiro" : font === "deco" ? "CinzelDeco" : "Cinzel";
  const out = interpolate(f, [s(len) - s(0.45), s(len)], [1, 0], clamp);
  const outBlur = interpolate(f, [s(len) - s(0.45), s(len)], [0, 14], clamp);
  const spread = interpolate(f, [0, s(len)], [track + 0.08, track], { easing: Easing.out(Easing.cubic) });
  const sc = interpolate(f, [0, s(len)], [1.06, 1.0]);
  // one block per line; each line is fitted to the frame width; words never break.
  // Devanagari is revealed word by word (conjuncts and matras must stay whole), Latin letter by letter.
  const lines = text.split("\n");
  const em = font === "tiro" ? 0.5 : font === "deco" ? 0.85 : 0.82;           // average advance per character, in em
  let k = 0;
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", top: y, width: "100%", textAlign: "center", opacity: out,
        filter: `blur(${outBlur}px) drop-shadow(0 0 18px rgba(255,170,70,0.55)) drop-shadow(0 4px 6px rgba(0,0,0,0.9))`,
        transform: `scale(${sc})` }}>
        {lines.map((ln, li) => {
          const tr = font === "tiro" ? 0 : spread;
          const fit = Math.min(size, 880 / (Array.from(ln).length * (em + tr)));
          const units = font === "tiro" ? ln.split(/(\s+)/) : ln.split(/( )/);
          return (
            <div key={li} style={{ fontFamily: fam, fontWeight: weight, fontSize: fit, lineHeight: 1.3,
              letterSpacing: `${tr}em`, whiteSpace: "nowrap" }}>
              {units.map((w, wi) => {
                if (/^\s+$/.test(w)) return <span key={wi}>{"\u00a0"}</span>;
                const parts = font === "tiro" ? [w] : Array.from(w);
                return (
                  <span key={wi} style={{ display: "inline-block", whiteSpace: "nowrap" }}>
                    {parts.map((u, i) => {
                      const t0 = s(0.1 + (k++) * (font === "tiro" ? 0.18 : stagger));
                      const a = interpolate(f, [t0, t0 + s(0.5)], [0, 1], clamp);
                      return <span key={i} style={{ ...goldText(f), display: "inline-block", opacity: a,
                        filter: `blur(${(1 - a) * 16}px)`, transform: `translateY(${(1 - a) * 22}px)` }}>{u}</span>;
                    })}
                  </span>
                );
              })}
            </div>
          );
        })}
      </div>
      {flare ? <Flare y={y + size * 0.6} at={0.15} /> : null}
    </AbsoluteFill>
  );
};

// the production's calligraphic title, re-lit as molten gold with a burn-in, sun rays and embers
const Title: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const reveal = interpolate(f, [s(0.05), s(1.2)], [0, 112], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const heat = interpolate(f, [0, s(0.6), s(2.0)], [1, 0.6, 0], clamp);
  const sc = interpolate(f, [0, s(len)], [1.14, 1.0], { easing: Easing.out(Easing.quad) });
  const out = interpolate(f, [s(len) - s(0.5), s(len)], [1, 0], clamp);
  const rays = f * 0.15;
  const W = 980, H = Math.round(980 * 1200 / 3120);
  const mask: React.CSSProperties = { WebkitMaskImage: `url(${staticFile(P + "logo_mask.png")})`,
    maskImage: `url(${staticFile(P + "logo_mask.png")})`, WebkitMaskSize: "100% 100%", maskSize: "100% 100%" };
  return (
    <AbsoluteFill style={{ opacity: out, background: "radial-gradient(circle at 50% 44%, #3d1d05 0%, #140802 50%, #000 85%)" }}>
      <AbsoluteFill style={{ opacity: 0.35 * interpolate(f, [0, s(1)], [0, 1], clamp), mixBlendMode: "screen",
        background: `conic-gradient(from ${rays}deg at 50% 44%, ${Array.from({ length: 24 }, (_, i) =>
          `rgba(255,170,60,${i % 2 ? 0 : 0.35}) ${i * 15}deg ${(i + 1) * 15}deg`).join(",")})`,
        WebkitMaskImage: "radial-gradient(circle at 50% 44%, black 0%, transparent 55%)",
        maskImage: "radial-gradient(circle at 50% 44%, black 0%, transparent 55%)" }} />
      <Embers n={70} strength={1.2} />
      <div style={{ position: "absolute", left: (1080 - W) / 2, top: 845 - H / 2 - 120, width: W, height: H,
        transform: `scale(${sc})`, clipPath: `inset(0 ${100 - reveal}% 0 0)`,
        filter: `drop-shadow(0 0 ${20 + 40 * heat}px rgba(255,${150 + 80 * heat},80,0.85)) drop-shadow(0 6px 8px rgba(0,0,0,0.9))` }}>
        <div style={{ ...mask, position: "absolute", inset: 0, backgroundImage: GOLD_FILL, backgroundSize: "260% 100%",
          backgroundPosition: `${110 - ((f * 2.2) % 220)}% 50%` }} />
        <div style={{ ...mask, position: "absolute", inset: 0, background: "#fff6e0", opacity: heat }} />
      </div>
      <Sequence from={s(0.1)}><Flare y={845 - 120} at={0.0} len={1.8} /></Sequence>
      <Sequence from={s(1.3)} durationInFrames={s(len) - s(1.3)}>
        <CineText text="MAHANATYA" len={len - 1.3} y={1120} size={96} track={0.42} weight={900} flare={false} />
      </Sequence>
      <Sequence from={s(2.1)} durationInFrames={s(len) - s(2.1)}>
        <CineText text="भारतवर्षातील अलौकिक धर्मयुद्ध" len={len - 2.1} y={1290} size={64} font="tiro" flare={false} />
      </Sequence>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const bg = interpolate(f, [0, s(1)], [0, 1], clamp);
  const line = (t: number) => interpolate(f, [s(t), s(t + 0.7)], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill style={{ opacity: bg, background: "radial-gradient(circle at 50% 40%, #2e1604 0%, #0b0502 55%, #000 90%)" }} />
      <Embers n={45} strength={0.8} />
      <Sequence from={0}><CineText text="28 & 29 JANUARY" len={len} y={560} size={98} weight={900} track={0.06} /></Sequence>
      <Sequence from={s(0.35)}><CineText text="2027" len={len - 0.35} y={690} size={120} font="deco" track={0.3} flare={false} /></Sequence>
      <Sequence from={s(0.9)}>
        <CineText text="GANESH KALA KRIDA MANCH" len={len - 0.9} y={890} size={54} weight={700} track={0.14} flare={false} />
      </Sequence>
      <Sequence from={s(1.1)}><CineText text="SWARGATE · PUNE" len={len - 1.1} y={965} size={48} weight={400} track={0.3} flare={false} /></Sequence>
      <div style={{ position: "absolute", top: 1090, left: 540 - 200 * line(1.4), width: 400 * line(1.4), height: 2,
        background: "linear-gradient(90deg, transparent, #e9bd5c, transparent)" }} />
      <Sequence from={s(1.6)}>
        <CineText text="ORGANISED BY" len={len - 1.6} y={1150} size={30} weight={400} track={0.4} flare={false} />
      </Sequence>
      <Sequence from={s(1.8)}>
        <CineText text="ROTARY CLUB OF PUNE DECCAN GYMKHANA" len={len - 1.8} y={1200} size={40} weight={700} track={0.05} flare={false} />
      </Sequence>
      <Sequence from={s(2.4)}>
        <CineText text={"IN SUPPORT OF\nBREATHING HOPE · GIFT OF LIFE\nROTARY HAPPY SCHOOL"} len={len - 2.4} y={1310}
          size={38} weight={400} track={0.08} flare={false} stagger={0.012} />
      </Sequence>
      <Sequence from={s(2.9)}>
        <CineText text="SINDHUSANKALPA ENTERTAINMENT PRESENTS" len={len - 2.9} y={1520} size={32} weight={400} track={0.12}
          flare={false} stagger={0.015} />
      </Sequence>
    </AbsoluteFill>
  );
};

// camera shake on the big hits
const shake = (f: number) => {
  const hits = [s(14.2), s(26.0), s(39.5)];
  let dx = 0, dy = 0;
  for (const h of hits) {
    const k = f - h;
    if (k >= 0 && k < 10) {
      const a = 14 * Math.exp(-k / 3);
      dx += a * (random(`sx${f}`) - 0.5) * 2; dy += a * (random(`sy${f}`) - 0.5) * 2;
    }
  }
  return `translate(${dx}px, ${dy}px)`;
};

// [node, start s, length s]
export const Teaser45: React.FC = () => {
  const f = useCurrentFrame();
  const seq: [React.ReactNode, number, number][] = [
    // cold open
    [<Embers n={35} strength={0.7} />, 0, 3.0],
    [<CineText text="TWO DEEPOTSAVS" len={2.6} y={850} size={104} weight={900} />, 0.35, 2.6],
    [<Shot src={P + "c1.mp4"} len={2.3} zoom={[1.12, 1.02]} />, 3.0, 2.3],
    [<Shot src={P + "c2.mp4"} len={2.7} zoom={[1.0, 1.1]} />, 5.2, 2.7],
    [<CineText text={"A JOURNEY\nACROSS CENTURIES"} len={2.5} y={1180} size={78} weight={700} />, 5.35, 2.5],
    [<Shot src={P + "c3.mp4"} len={1.9} zoom={[1.15, 1.05]} hard />, 7.8, 1.9],
    [<Shot src={P + "c4.mp4"} len={1.9} zoom={[1.05, 1.14]} hard />, 9.6, 1.9],
    [<Shot src={P + "c5.mp4"} len={2.9} zoom={[1.0, 1.12]} />, 11.4, 2.9],
    // the divine war
    [<Flash len={0.3} color="#ffd9a0" />, 14.2, 0.3],
    [<Embers n={80} strength={1.3} />, 14.2, 2.4],
    [<CineText text={"THE DIVINE WAR\nOF DHARMA"} len={2.4} y={760} size={100} weight={900} stagger={0.03} />, 14.25, 2.4],
    // montage on the drums
    [<Shot src={P + "m1.mp4"} len={1.15} zoom={[1.2, 1.08]} hard />, 16.6, 1.15],
    [<Shot src={P + "m2.mp4"} len={1.05} zoom={[1.05, 1.18]} hard />, 17.7, 1.05],
    [<Shot src={P + "m3.mp4"} len={0.9} zoom={[1.15, 1.05]} hard />, 18.7, 0.9],
    [<Shot src={P + "m4.mp4"} len={0.85} zoom={[1.05, 1.2]} hard />, 19.55, 0.85],
    [<Shot src={P + "m5.mp4"} len={0.75} zoom={[1.25, 1.12]} hard />, 20.35, 0.75],
    [<Shot src={P + "m6.mp4"} len={0.75} zoom={[1.05, 1.2]} hard />, 21.05, 0.75],
    [<Shot src={P + "m7.mp4"} len={0.65} zoom={[1.2, 1.3]} hard />, 21.75, 0.65],
    [<Shot src={P + "m8.mp4"} len={0.7} zoom={[1.1, 1.25]} hard />, 22.35, 0.7],
    [<Shot src={P + "w1.mp4"} len={2.6} zoom={[1.0, 1.14]} />, 23.0, 2.6],
    [<CineText text={"ONE STAGE\nONE EPIC"} len={2.4} y={1240} size={88} weight={900} />, 23.1, 2.4],
    // title
    [<Flash len={0.4} />, 26.0, 0.4],
    [<Title len={5.4} />, 26.0, 5.4],
    // Pune, get ready
    [<Shot src={P + "d1.mp4"} len={3.5} zoom={[1.0, 1.12]} />, 31.4, 3.5],
    [<CineText text="पुणेकरांनो, सज्ज व्हा!" len={3.2} y={1180} size={104} font="tiro" />, 31.6, 3.2],
    [<Shot src={P + "e1.mp4"} len={2.9} zoom={[1.12, 1.0]} />, 34.8, 2.9],
    [<CineText text="PUNE, GET READY" len={2.6} y={1260} size={86} weight={900} />, 34.95, 2.6],
    [<Shot src={P + "f1.mp4"} len={2.0} zoom={[1.0, 1.08]} />, 37.6, 2.0],
    // dates
    [<Flash len={0.3} color="#ffe2b0" />, 39.5, 0.3],
    [<EndCard len={5.5} />, 39.5, 5.5],
  ];
  const fadeOut = interpolate(f, [s(44.2), s(45)], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ background: "black" }}>
      <style>{fontCss}</style>
      <AbsoluteFill style={{ transform: shake(f), opacity: fadeOut }}>
        {seq.map(([node, start, len], i) => (
          <Sequence key={i} from={s(start)} durationInFrames={s(len)}>{node}</Sequence>
        ))}
      </AbsoluteFill>
      <Audio src={staticFile(P + "sound.wav")} />
    </AbsoluteFill>
  );
};
