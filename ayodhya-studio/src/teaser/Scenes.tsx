import {AbsoluteFill, Easing, Interactive, interpolate, useCurrentFrame} from 'remotion';
import {Ornament} from './Ornament';
import {CREAM, GOLD, amita, cinzel, eczar, goldText} from './theme';

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// Fades a scene in from black and out to black over `fade` frames.
const SceneFade: React.FC<{dur: number; fade?: number; children: React.ReactNode}> = ({
  dur,
  fade = 12,
  children,
}) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, fade, dur - fade, dur], [0, 1, 1, 0], clamp);
  return (
    <AbsoluteFill
      style={{
        opacity,
        justifyContent: 'center',
        alignItems: 'center',
        padding: '160px 90px',
        textAlign: 'center',
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

// 1. Hook: a sun disc rises, then the rallying cry.
export const Hook: React.FC<{dur: number}> = ({dur}) => {
  const frame = useCurrentFrame();
  return (
    <SceneFade dur={dur} fade={8}>
      <Interactive.Div
        name="Rising sun"
        style={{
          position: 'absolute',
          left: 390,
          width: 300,
          height: 300,
          borderRadius: '50%',
          background: 'radial-gradient(circle, #fff4cf 0%, #f5c04f 45%, #c46a12 75%, rgba(196,106,18,0) 100%)',
          boxShadow: '0 0 160px 60px rgba(245,160,50,0.45)',
          top: interpolate(frame, [0, 70], [1500, 520], {...clamp, easing: Easing.bezier(0.16, 1, 0.3, 1)}),
          opacity: interpolate(frame, [0, 20], [0, 1], clamp),
        }}
      />
      <Interactive.Div
        name="Hook line"
        style={{
          ...goldText,
          fontFamily: eczar,
          fontWeight: 800,
          fontSize: 118,
          lineHeight: 1.25,
          marginTop: 620,
          opacity: interpolate(frame, [22, 40], [0, 1], clamp),
          scale: interpolate(frame, [22, 60], [1.25, 1], {...clamp, easing: Easing.bezier(0.16, 1, 0.3, 1), output: 'perceptual-scale'}),
          backgroundPosition: interpolate(frame, [0, 90], ['0% 50%', '100% 50%'], clamp),
        }}
      >
        पुणेकरांनो,
        <br />
        सज्ज व्हा!
      </Interactive.Div>
    </SceneFade>
  );
};

// 2. Credit: the presenting club.
export const Presents: React.FC<{dur: number}> = ({dur}) => {
  const frame = useCurrentFrame();
  return (
    <SceneFade dur={dur}>
      <Interactive.Div
        name="Club name"
        style={{
          fontFamily: cinzel,
          fontWeight: 700,
          fontSize: 72,
          lineHeight: 1.3,
          letterSpacing: 6,
          color: CREAM,
          textShadow: '0 0 30px rgba(233,196,106,0.4)',
          opacity: interpolate(frame, [6, 26], [0, 1], clamp),
          translate: interpolate(frame, [6, 40], ['0px 40px', '0px 0px'], {...clamp, easing: Easing.bezier(0.16, 1, 0.3, 1)}),
        }}
      >
        ROTARY CLUB OF
        <br />
        PUNE DECCAN
        <br />
        GYMKHANA
      </Interactive.Div>
      <div style={{marginTop: 50}}>
        <Ornament delay={24} />
      </div>
      <Interactive.Div
        name="Presents"
        style={{
          marginTop: 40,
          fontFamily: cinzel,
          fontWeight: 700,
          fontSize: 52,
          letterSpacing: 14,
          color: GOLD,
          opacity: interpolate(frame, [34, 54], [0, 1], clamp),
        }}
      >
        PRESENTS
      </Interactive.Div>
    </SceneFade>
  );
};

// 3. The epic line from the posters.
export const Epic: React.FC<{dur: number}> = ({dur}) => {
  const frame = useCurrentFrame();
  return (
    <SceneFade dur={dur}>
      <Interactive.Div
        name="Epic line"
        style={{
          ...goldText,
          fontFamily: eczar,
          fontWeight: 800,
          fontSize: 112,
          lineHeight: 1.3,
          opacity: interpolate(frame, [4, 24], [0, 1], clamp),
          scale: interpolate(frame, [0, 120], [1.08, 0.98], {...clamp, output: 'perceptual-scale'}),
          backgroundPosition: interpolate(frame, [0, 120], ['100% 50%', '0% 50%'], clamp),
        }}
      >
        भारतवर्षातील
        <br />
        अलौकिक
        <br />
        धर्मयुद्ध
      </Interactive.Div>
      <Interactive.Div
        name="Epic line English"
        style={{
          marginTop: 56,
          fontFamily: cinzel,
          fontWeight: 700,
          fontSize: 44,
          lineHeight: 1.4,
          letterSpacing: 4,
          color: CREAM,
          opacity: interpolate(frame, [30, 50], [0, 0.9], clamp),
        }}
      >
        THE EXTRAORDINARY
        <br />
        DHARMA-YUDDHA OF BHARATVARSHA
      </Interactive.Div>
    </SceneFade>
  );
};

// 4. Title reveal: अयोध्या in gold with a light sweep.
export const TitleReveal: React.FC<{dur: number}> = ({dur}) => {
  const frame = useCurrentFrame();
  return (
    <SceneFade dur={dur} fade={6}>
      <Interactive.Div
        name="Flash"
        style={{
          position: 'absolute',
          inset: 0,
          background: 'radial-gradient(circle at 50% 45%, #fff3c8 0%, rgba(255,200,90,0.6) 30%, rgba(0,0,0,0) 70%)',
          opacity: interpolate(frame, [0, 4, 30], [0, 1, 0], clamp),
        }}
      />
      <Interactive.Div
        name="Ayodhya title"
        style={{
          ...goldText,
          fontFamily: amita,
          fontWeight: 700,
          fontSize: 260,
          lineHeight: 1.35,
          paddingTop: 20,
          scale: interpolate(frame, [0, 40, dur], [1.6, 1, 0.94], {...clamp, easing: Easing.bezier(0.16, 1, 0.3, 1), output: 'perceptual-scale'}),
          opacity: interpolate(frame, [0, 10], [0, 1], clamp),
          backgroundPosition: interpolate(frame, [10, 120], ['0% 50%', '100% 50%'], clamp),
        }}
      >
        अयोध्या
      </Interactive.Div>
      <div style={{marginTop: 10}}>
        <Ornament delay={30} width={600} />
      </div>
      <Interactive.Div
        name="Ek mahanatya"
        style={{
          marginTop: 36,
          fontFamily: eczar,
          fontWeight: 800,
          fontSize: 84,
          color: CREAM,
          textShadow: '0 0 24px rgba(233,196,106,0.5)',
          opacity: interpolate(frame, [40, 60], [0, 1], clamp),
          translate: interpolate(frame, [40, 70], ['0px 30px', '0px 0px'], {...clamp, easing: Easing.bezier(0.16, 1, 0.3, 1)}),
        }}
      >
        एक महानाट्य
      </Interactive.Div>
      <Interactive.Div
        name="Title English"
        style={{
          marginTop: 30,
          fontFamily: cinzel,
          fontWeight: 700,
          fontSize: 46,
          letterSpacing: 12,
          color: GOLD,
          opacity: interpolate(frame, [60, 80], [0, 1], clamp),
        }}
      >
        AYODHYA · A MAHANATYA
      </Interactive.Div>
    </SceneFade>
  );
};

// 5. The cause.
export const Cause: React.FC<{dur: number}> = ({dur}) => {
  const frame = useCurrentFrame();
  return (
    <SceneFade dur={dur}>
      <Interactive.Div
        name="Cause line Marathi"
        style={{
          ...goldText,
          fontFamily: eczar,
          fontWeight: 800,
          fontSize: 100,
          lineHeight: 1.35,
          opacity: interpolate(frame, [4, 22], [0, 1], clamp),
          backgroundPosition: interpolate(frame, [0, 150], ['0% 50%', '100% 50%'], clamp),
        }}
      >
        महानाट्य पहा,
        <br />
        एका बाळाला
        <br />
        जीवनदान द्या
      </Interactive.Div>
      <Interactive.Div
        name="Cause line English"
        style={{
          marginTop: 50,
          fontFamily: cinzel,
          fontWeight: 700,
          fontSize: 50,
          lineHeight: 1.4,
          letterSpacing: 3,
          color: CREAM,
          opacity: interpolate(frame, [26, 44], [0, 1], clamp),
        }}
      >
        WATCH A MAHANATYA.
        <br />
        GIVE A CHILD A HEARTBEAT.
      </Interactive.Div>
      <div style={{marginTop: 56}}>
        <Ornament delay={44} />
      </div>
      <Interactive.Div
        name="Causes"
        style={{
          marginTop: 44,
          fontFamily: cinzel,
          fontWeight: 700,
          fontSize: 44,
          lineHeight: 1.6,
          letterSpacing: 4,
          color: GOLD,
          opacity: interpolate(frame, [54, 74], [0, 1], clamp),
        }}
      >
        GIFT OF LIFE
        <br />
        BREATHING HOPE
        <br />
        ROTARY HAPPY SCHOOL
      </Interactive.Div>
    </SceneFade>
  );
};

// 6. End card: dates, venue, booking.
export const EndCard: React.FC<{dur: number}> = ({dur}) => {
  const frame = useCurrentFrame();
  return (
    <SceneFade dur={dur} fade={10}>
      <Interactive.Div
        name="End title"
        style={{
          ...goldText,
          fontFamily: amita,
          fontWeight: 700,
          fontSize: 170,
          lineHeight: 1.35,
          opacity: interpolate(frame, [0, 16], [0, 1], clamp),
          backgroundPosition: interpolate(frame, [0, 200], ['100% 50%', '0% 50%'], clamp),
        }}
      >
        अयोध्या
      </Interactive.Div>
      <Ornament delay={10} width={600} />
      <Interactive.Div
        name="Dates"
        style={{
          marginTop: 60,
          fontFamily: cinzel,
          fontWeight: 700,
          fontSize: 96,
          lineHeight: 1.15,
          color: CREAM,
          textShadow: '0 0 30px rgba(233,196,106,0.45)',
          opacity: interpolate(frame, [14, 32], [0, 1], clamp),
          scale: interpolate(frame, [14, 44], [0.9, 1], {...clamp, easing: Easing.bezier(0.16, 1, 0.3, 1), output: 'perceptual-scale'}),
        }}
      >
        28 & 29
        <br />
        JANUARY 2027
      </Interactive.Div>
      <Interactive.Div
        name="Venue"
        style={{
          marginTop: 50,
          fontFamily: cinzel,
          fontWeight: 700,
          fontSize: 50,
          lineHeight: 1.4,
          letterSpacing: 3,
          color: GOLD,
          opacity: interpolate(frame, [30, 48], [0, 1], clamp),
        }}
      >
        GANESH KALA KRIDA MANCH
        <br />
        SWARGATE, PUNE
      </Interactive.Div>
      <Interactive.Div
        name="Booking"
        style={{
          marginTop: 80,
          padding: '26px 56px',
          border: `3px solid ${GOLD}`,
          borderRadius: 18,
          fontFamily: cinzel,
          fontWeight: 700,
          fontSize: 44,
          letterSpacing: 2,
          whiteSpace: 'nowrap',
          color: '#1a0605',
          background: 'linear-gradient(100deg, #c98b2a, #f5d77f, #c98b2a)',
          boxShadow: '0 0 40px rgba(233,196,106,0.5)',
          opacity: interpolate(frame, [50, 66], [0, 1], clamp),
          scale: interpolate(frame, [50, 70, 85, 100], [0.85, 1, 1.05, 1], {...clamp, output: 'perceptual-scale'}),
        }}
      >
        BOOK ON BOOKMYSHOW
      </Interactive.Div>
    </SceneFade>
  );
};
