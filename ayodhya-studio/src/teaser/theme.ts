import {loadFont} from '@remotion/fonts';
import {staticFile} from 'remotion';

// Fonts are bundled in public/fonts (SIL Open Font License, from Google Fonts)
// so renders work offline.
const DEVA = 'U+0900-097F, U+1CD0-1CF9, U+200C-200D, U+20A8, U+20B9, U+25CC, U+A830-A839, U+A8E0-A8FF';
const LATIN = 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+2074, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD';

// Title: Amita (calligraphic). Marathi lines: Eczar. English: Cinzel Decorative.
export const amita = 'Amita';
export const eczar = 'Eczar';
export const cinzel = 'Cinzel Decorative';

loadFont({family: amita, url: staticFile('fonts/amita-700-deva.woff2'), weight: '700', unicodeRange: DEVA});
loadFont({family: amita, url: staticFile('fonts/amita-700-latin.woff2'), weight: '700', unicodeRange: LATIN});
loadFont({family: eczar, url: staticFile('fonts/eczar-800-deva.woff2'), weight: '800', unicodeRange: DEVA});
loadFont({family: eczar, url: staticFile('fonts/eczar-800-latin.woff2'), weight: '800', unicodeRange: LATIN});
loadFont({family: cinzel, url: staticFile('fonts/cinzel-decorative-700.woff2'), weight: '700'});

export const GOLD = '#E9C46A';
export const CREAM = '#F6E7C1';

// Gold-leaf text: a moving gradient clipped to the glyphs.
export const goldText: React.CSSProperties = {
  backgroundImage:
    'linear-gradient(100deg, #8a5a16 0%, #d9a441 22%, #fff2c2 32%, #e9c46a 42%, #a66d1c 60%, #f5d77f 78%, #8a5a16 100%)',
  backgroundSize: '300% 100%',
  WebkitBackgroundClip: 'text',
  backgroundClip: 'text',
  color: 'transparent',
  filter: 'drop-shadow(0 0 18px rgba(233, 196, 106, 0.35))',
};
