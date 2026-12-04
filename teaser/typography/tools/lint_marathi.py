"""Marathi text QA: glyph coverage per font, Unicode hygiene, known misspellings and Hindi substitutions.
Usage: python3 -I tools/lint_marathi.py strings.mr.json   (exit 1 on any error)"""
import json, sys, unicodedata, re, pathlib
from fontTools.ttLib import TTFont
HERE = pathlib.Path(__file__).resolve().parent.parent
FONTS = {"Tiro Devanagari Marathi": "fonts/tirodevanagarimarathi/TiroDevanagariMarathi-Regular.ttf",
         "Noto Serif Devanagari": "fonts/notoserifdevanagari/NotoSerifDevanagari[wdth,wght].ttf",
         "Mukta": "fonts/mukta/Mukta-Bold.ttf"}
# wrong -> right. Variants seen on the supplied posters plus common Hindi substitutions.
BANNED = {"भारतपर्वातील": "भारतवर्षातील", "महानाटय": "महानाट्य", "महानाटक": "महानाट्य",
          "जनवरी": "जानेवारी", "और": "आणि", "में": "मध्ये", "प्रस्तुति": "प्रस्तुत",
          "निर्माता": "निर्मिती", "निर्देशक": "दिग्दर्शक", "पुणेकरानो": "पुणेकरांनो",
          "अयोद्ध्या": "अयोध्या", "आयोध्या": "अयोध्या"}
MATRA = re.compile("[ा-ौॢॣ]")
def lint(items):
    errs, warns = [], []
    cmaps = {n: TTFont(HERE / p).getBestCmap() for n, p in FONTS.items()}
    for it in items:
        t, i = it["text"], it["id"]
        if unicodedata.normalize("NFC", t) != t: errs.append(f"{i}: not NFC-normalised")
        for n, cm in cmaps.items():
            miss = sorted({c for c in t if not c.isspace() and ord(c) not in cm})
            if miss: errs.append(f"{i}: {n} lacks glyphs {miss}")
        for bad, good in BANNED.items():
            # whole-word match: a Devanagari letter or sign on either side means it is part of another word
            if re.search(f"(?<![\u0900-\u097f]){re.escape(bad.strip())}(?![\u0900-\u097f])", t):
                errs.append(f"{i}: '{bad.strip()}' should be '{good.strip()}'")
        if re.search(MATRA.pattern + "{2,}", t): errs.append(f"{i}: two vowel signs in a row")
        if re.search("(^|\\s)[ा-्]", t): errs.append(f"{i}: vowel sign or halant with no consonant")
        if re.search("्(\\s|$|[,.!…])", t): warns.append(f"{i}: word ends in halant (check intended)")
        if "़" in t: warns.append(f"{i}: nukta used (rare in Marathi; check)")
        if re.search("[0-9]", t): warns.append(f"{i}: Latin digits; Marathi copy uses ०-९")
        if "UNCONFIRMED" in it.get("source", ""): warns.append(f"{i}: fact not yet confirmed: {it['source']}")
    return errs, warns
if __name__ == "__main__":
    e, w = lint(json.load(open(sys.argv[1], encoding="utf-8")))
    for x in e: print("ERROR  ", x)
    for x in w: print("WARN   ", x)
    print(f"{len(e)} errors, {len(w)} warnings"); sys.exit(1 if e else 0)
