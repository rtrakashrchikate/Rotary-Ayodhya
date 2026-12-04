// 14 s visual proof of the open-source pipeline (4 Dec 2026). Picture: Wan 2.2 clips generated on Modal from
// Z-Image keyframes and Qwen edits (all Apache-2.0); sound: synthesised in code (teaser/studio/proof/make_sound.py);
// Marathi set here with the project fonts, strings from typography/strings.mr.json (linted).
// Clips are conformed to 24 fps 1080x1920 into public/proof/ first (teaser/studio/proof/assemble.sh); they are
// git-ignored because the repository is public.
import { AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";

const FPS = 24;
const s = (sec: number) => Math.round(sec * FPS);
const GOLD = "#E8C27A";
const fontCss = `
@font-face{font-family:Tiro;src:url(${staticFile("fonts/TiroDevanagariMarathi-Regular.ttf")})}
@font-face{font-family:NotoSans;src:url(${staticFile("fonts/NotoSansDevanagari.ttf")})}`;

// [file, start s, length s, clip offset s]
const SHOTS: [string, number, number, number][] = [
  ["proof/wall.mp4", 0, 2.75, 0.5],
  ["proof/eye.mp4", 2.5, 3.25, 0.4],
  ["proof/relief.mp4", 5.5, 3.75, 0.6],
  ["proof/ram.mp4", 9.0, 2.75, 1.0],
];
const XFADE = 0.25;

const Shot: React.FC<{ src: string; len: number; offset: number }> = ({ src, len, offset }) => {
  const f = useCurrentFrame();
  const opacity = interpolate(f, [0, s(XFADE), s(len) - s(XFADE), s(len)], [0, 1, 1, 1], { extrapolateRight: "clamp" });
  const scale = interpolate(f, [0, s(len)], [1.0, 1.04]);
  return (
    <AbsoluteFill style={{ opacity }}>
      <OffthreadVideo src={staticFile(src)} startFrom={s(offset)} muted
        style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${scale})` }} />
    </AbsoluteFill>
  );
};

const Title: React.FC = () => {
  const f = useCurrentFrame();
  const glow = interpolate(f, [0, s(0.6)], [0, 1], { extrapolateRight: "clamp" });
  const rise = interpolate(f, [0, s(1.2)], [30, 0], { extrapolateRight: "clamp" });
  const sub = interpolate(f, [s(0.7), s(1.3)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 46%, #3a2408 0%, #0b0704 62%)",
      alignItems: "center", justifyContent: "center", opacity: glow }}>
      <div style={{ fontFamily: "Tiro", fontSize: 250, color: GOLD, transform: `translateY(${rise}px)`,
        textShadow: "0 0 40px rgba(232,194,122,0.55)", lineHeight: 1.2 }}>अयोध्या</div>
      <div style={{ fontFamily: "Tiro", fontSize: 84, color: "#F3E3C0", opacity: sub, marginTop: 10 }}>महानाट्य</div>
      <div style={{ fontFamily: "Tiro", fontSize: 60, color: "#CBB48A", opacity: sub, marginTop: 120 }}>पुण्यात लवकरच…</div>
    </AbsoluteFill>
  );
};

export const Proof: React.FC = () => (
  <AbsoluteFill style={{ background: "black" }}>
    <style>{fontCss}</style>
    {SHOTS.map(([src, start, len, offset]) => (
      <Sequence key={src} from={s(start)} durationInFrames={s(len)}>
        <Shot src={src} len={len} offset={offset} />
      </Sequence>
    ))}
    <Sequence from={s(11.5)} durationInFrames={s(2.5)}>
      <Title />
    </Sequence>
    <Audio src={staticFile("proof/sound.wav")} />
  </AbsoluteFill>
);
