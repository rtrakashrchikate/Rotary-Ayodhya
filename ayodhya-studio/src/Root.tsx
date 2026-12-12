import {Composition, Folder} from 'remotion';
import {Teaser} from './teaser/Teaser';

export const RemotionRoot: React.FC = () => {
  return (
    <Folder name="Ayodhya">
      <Composition
        id="Teaser30"
        component={Teaser}
        durationInFrames={900}
        fps={30}
        width={1080}
        height={1920}
      />
    </Folder>
  );
};
