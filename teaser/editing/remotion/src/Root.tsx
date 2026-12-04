import { Composition } from "remotion";
import { MyComposition } from "./Composition";
import { Animatic } from "./Animatic";
import { Proof } from "./Proof";
import { Teaser30 } from "./Teaser30";
import { Teaser45 } from "./Teaser45";
import { Teaser3 } from "./Teaser3";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <MyComposition />
      <Composition id="Animatic90" component={Animatic} durationInFrames={90 * 24} fps={24} width={540} height={960} defaultProps={{ from: 0 }} />
      <Composition id="Animatic15" component={Animatic} durationInFrames={15 * 24} fps={24} width={1080} height={1920} defaultProps={{ from: 0 }} />
      <Composition id="Proof14" component={Proof} durationInFrames={14 * 24} fps={24} width={1080} height={1920} />
      <Composition id="Teaser3" component={Teaser3} durationInFrames={45 * 24} fps={24} width={1080} height={1920} />
      <Composition id="Teaser45" component={Teaser45} durationInFrames={45 * 24} fps={24} width={1080} height={1920} />
      <Composition id="Teaser30" component={Teaser30} durationInFrames={30 * 24} fps={24} width={1080} height={1920} />
    </>
  );
};
