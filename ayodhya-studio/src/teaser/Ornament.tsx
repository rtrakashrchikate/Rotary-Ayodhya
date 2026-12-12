import {interpolate, useCurrentFrame} from 'remotion';
import {GOLD} from './theme';

// A thin gold rule with a centre diamond that draws outward.
export const Ornament: React.FC<{delay?: number; width?: number}> = ({delay = 0, width = 520}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [delay, delay + 20], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  return (
    <div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 18, width}}>
      <div style={{height: 2, flex: 1, background: `linear-gradient(90deg, transparent, ${GOLD})`, scale: `${p} 1`, transformOrigin: 'right'}} />
      <div style={{width: 14, height: 14, rotate: '45deg', background: GOLD, opacity: p, boxShadow: `0 0 14px ${GOLD}`}} />
      <div style={{height: 2, flex: 1, background: `linear-gradient(90deg, ${GOLD}, transparent)`, scale: `${p} 1`, transformOrigin: 'left'}} />
    </div>
  );
};
