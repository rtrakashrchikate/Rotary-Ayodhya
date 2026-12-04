import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame, useVideoConfig, interpolate } from "remotion";
import m from "./data/shots.json";

// Timing animatic v0: boards only, generated from the validated manifest (preproduction/data/shots.json).
// No generated footage. Every board says BOARD; every title says PLACEHOLDER.
const fontCss = `
@font-face{font-family:Tiro;src:url(${staticFile("fonts/TiroDevanagariMarathi-Regular.ttf")})}
@font-face{font-family:NotoSans;src:url(${staticFile("fonts/NotoSansDevanagari.ttf")})}`;
const BLUE = "#0B1026", INDIGO = "#1B2250", GOLD = "#E9C46A", AGOLD = "#A87A2A", AMBER = "#FFB347";
type Shot = (typeof m.shots)[number];
const tc = (t: number) => `${Math.floor(t / 60)}:${(t % 60).toFixed(1).padStart(4, "0")}`;

export const Animatic: React.FC<{ from: number }> = ({ from }) => {
  const f = useCurrentFrame(); const { fps, width } = useVideoConfig();
  const t = from + f / fps; const u = width / 1080;
  const shot = (m.shots as Shot[]).find((s) => t >= s.start && t < s.end) ?? m.shots[m.shots.length - 1];
  const vo = m.voiceover.find((v) => t >= v.start && t < v.start + v.slot_s);
  const cards = m.cards.filter((c) => t >= c.start && t < c.end);
  const cue = [...m.audio_cues].reverse().find((a) => a.t <= t);
  const local = (t - shot.start) / (shot.end - shot.start);
  const fade = interpolate(t - shot.start, [0, 0.25], [0.4, 1], { extrapolateRight: "clamp" });
  const px = (n: number) => `${n * u}px`;
  return (
    <AbsoluteFill style={{ background: `linear-gradient(${BLUE}, ${INDIGO})`, color: "#EDE6D6", fontFamily: "NotoSans, sans-serif" }}>
      <style>{fontCss}</style>
      <div style={{ position: "absolute", top: px(230), left: px(64), right: px(64), opacity: fade }}>
        <div style={{ fontSize: px(34), color: AMBER, letterSpacing: px(1) }}>BOARD · {shot.id} · {tc(shot.start)}–{tc(shot.end)}{shot.relief_to_life ? " · RELIEF-TO-LIFE" : ""}</div>
        <div style={{ fontSize: px(52), color: GOLD, margin: `${px(14)} 0`, fontFamily: "Tiro, NotoSans" }}>{shot.sequence}</div>
        <div style={{ fontSize: px(38), lineHeight: 1.35 }}>{shot.picture}</div>
        <div style={{ fontSize: px(30), marginTop: px(24), color: "#B9B2C9" }}>Purpose: {shot.purpose}<br />Camera: {shot.camera} · Light: {shot.light}<br />In: {shot.transition_in}</div>
      </div>
      {cards.map((c) => (
        <div key={c.id} style={{ position: "absolute", left: 0, right: 0, top: px(c.id === "TITLE" ? 930 : c.id === "GENRE" ? 1180 : c.id === "TAGLINE" ? 1290 : 1180), textAlign: "center", fontFamily: "Tiro", color: GOLD, fontSize: px(c.id === "TITLE" ? 150 : c.id.startsWith("CARD") ? 44 : 56), padding: `0 ${px(70)}` }}>
          {c.text}<div style={{ fontFamily: "NotoSans", fontSize: px(22), color: AMBER }}>{c.id === "TITLE" ? "PLACEHOLDER — official title animation replaces this" : c.kind}</div>
        </div>
      ))}
      {vo && (
        <div style={{ position: "absolute", bottom: px(470), left: px(64), right: px(64), textAlign: "center", fontFamily: "Tiro", fontSize: px(58), color: "#FFF7E3", textShadow: "0 2px 8px #000" }}>{vo.text}</div>
      )}
      <div style={{ position: "absolute", bottom: px(440), left: px(64), right: px(64), height: px(6), background: "#2A3266" }}>
        <div style={{ width: `${local * 100}%`, height: "100%", background: AGOLD }} />
      </div>
      <div style={{ position: "absolute", bottom: px(380), left: px(64), fontSize: px(28), color: AMBER }}>♪ {cue?.cue}</div>
      <div style={{ position: "absolute", bottom: px(380), right: px(64), fontSize: px(28) }}>{tc(t)} / 1:30.0</div>
    </AbsoluteFill>
  );
};
