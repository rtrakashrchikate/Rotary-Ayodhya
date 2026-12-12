import {AbsoluteFill, interpolate, random, useCurrentFrame, useVideoConfig} from 'remotion';

const MOTES = new Array(70).fill(true).map((_, i) => ({
  x: random(`x${i}`) * 1080,
  y: random(`y${i}`) * 1920,
  size: 2 + random(`s${i}`) * 5,
  speed: 0.4 + random(`v${i}`) * 1.4,
  phase: random(`p${i}`) * Math.PI * 2,
}));

// Deep maroon-to-black field, slow embers rising, warm glow that breathes.
export const Background: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const glow = interpolate(frame, [0, 330, 360, durationInFrames], [0.35, 0.55, 0.9, 0.6], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        background:
          'radial-gradient(ellipse 90% 60% at 50% 45%, #4a1408 0%, #22070a 45%, #070204 100%)',
      }}
    >
      <AbsoluteFill
        style={{
          background:
            'radial-gradient(circle at 50% 42%, rgba(255,170,60,0.55) 0%, rgba(255,120,30,0.12) 30%, rgba(0,0,0,0) 55%)',
          opacity: glow,
        }}
      />
      {MOTES.map((m, i) => {
        const y = (m.y - frame * m.speed * 2 + 1920 * 4) % 1960;
        const x = m.x + Math.sin(frame / 40 + m.phase) * 18;
        const flicker = 0.35 + 0.65 * Math.abs(Math.sin(frame / 25 + m.phase));
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: x,
              top: y,
              width: m.size,
              height: m.size,
              borderRadius: '50%',
              background: '#ffcf7a',
              boxShadow: `0 0 ${m.size * 3}px #ff9d2e`,
              opacity: flicker * 0.8,
            }}
          />
        );
      })}
      <AbsoluteFill
        style={{
          background:
            'radial-gradient(ellipse 75% 70% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.85) 100%)',
        }}
      />
    </AbsoluteFill>
  );
};
