import {Audio} from '@remotion/media';
import {AbsoluteFill, Sequence, Track, staticFile, useVideoConfig} from 'remotion';
import {Background} from './Background';
import {Cause, EndCard, Epic, Hook, Presents, TitleReveal} from './Scenes';

// 30-second vertical teaser. Scene cuts sit on the score's drum hits
// (0, 3, 7, 11, 18, 23 s).
export const Teaser: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{backgroundColor: '#070204'}}>
      <Background />
      <Track name="Scenes">
        <Sequence name="Hook" from={0} durationInFrames={3 * fps}>
          <Hook dur={3 * fps} />
        </Sequence>
        <Sequence name="Presents" from={3 * fps} durationInFrames={4 * fps}>
          <Presents dur={4 * fps} />
        </Sequence>
        <Sequence name="Epic" from={7 * fps} durationInFrames={4 * fps}>
          <Epic dur={4 * fps} />
        </Sequence>
        <Sequence name="Title reveal" from={11 * fps} durationInFrames={7 * fps}>
          <TitleReveal dur={7 * fps} />
        </Sequence>
        <Sequence name="Cause" from={18 * fps} durationInFrames={5 * fps}>
          <Cause dur={5 * fps} />
        </Sequence>
        <Sequence name="End card" from={23 * fps} durationInFrames={7 * fps}>
          <EndCard dur={7 * fps} />
        </Sequence>
      </Track>
      <Audio name="Score" src={staticFile('teaser-score.mp3')} />
    </AbsoluteFill>
  );
};
