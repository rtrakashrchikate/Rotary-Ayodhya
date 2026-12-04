import { Composition } from "remotion";
import { MyComposition } from "./Composition";
import { Animatic } from "./Animatic";
import { Proof } from "./Proof";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <MyComposition />
      <Composition id="Animatic90" component={Animatic} durationInFrames={90 * 24} fps={24} width={540} height={960} defaultProps={{ from: 0 }} />
      <Composition id="Animatic15" component={Animatic} durationInFrames={15 * 24} fps={24} width={1080} height={1920} defaultProps={{ from: 0 }} />
      <Composition id="Proof14" component={Proof} durationInFrames={14 * 24} fps={24} width={1080} height={1920} />
    </>
  );
};
