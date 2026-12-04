"""Round 1 of the open-source benchmark: the 8 priority tests, a small number of generations each.
Writes bench/cases.round1.json (Freefield lab format). Prompts follow preproduction/05 and 06 and the safeguards:
Ram's face is never shown in a teaser frame (sheets are internal references); complexion syama, never lightened;
no modern temple, flags, text or logos; Hanuman never comic. Edit prompts here, then rerun this file."""
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cases.round1.json")
NO = (" No text, no letters, no logos, no watermark. Photoreal live-action cinema still, natural skin texture, "
      "real materials, no CGI look, no plastic or wax surfaces.")
CAM = {"camera": "the rich detail and fine grain of large-format 70mm film", "aspect": "9:16", "resolution": 1.5,
       "genre": " from an epic", "era": "", "palette": "warm amber and brown tones", "aperture": "aperture f/4, balanced depth of field"}
def still(id_, prompt, seed, **kw):
    v = {**CAM, "prompt": prompt + NO, "seed": seed, "lens": "clean, sharp modern rendering",
         "focal": "a natural 35mm perspective", "lighting": "cinematic lighting"}
    v.update(kw)
    return {"id": id_, "app": "cinema-studio", "values": v}
RAM_EXILE = ("Shri Ram of the Valmiki Ramayana in forest exile: a young prince with dark syama complexion, "
             "lean heroic build, long matted jata hair tied up, simple bark-fibre garments in earthy brown, "
             "a great wooden longbow in his left hand and a quiver of arrows on his back, one simple vertical tilak")
cases = [
  # 1 Shri Ram character design (internal sheet) and continuity
  still("k-ram-back-a", RAM_EXILE + ", seen from behind in rear three-quarter view, standing on a rock above a misty forest valley at dawn, "
        "face turned away, calm and dignified", 11, lighting="a strong light behind the subject, a glowing rim and flare"),
  still("k-ram-back-b", RAM_EXILE + ", seen from behind in rear three-quarter view, standing on a rock above a misty forest valley at dawn, "
        "face turned away, calm and dignified", 12, lighting="a strong light behind the subject, a glowing rim and flare"),
  still("k-ram-sheet", "Character reference sheet for costume continuity, neutral grey studio background, full figure, "
        + RAM_EXILE + ", three views side by side: back view, side view, three-quarter back view; face not visible in any view", 13,
        palette="natural color science", lighting="two soft lights crossing from opposite sides", aspect="16:9", resolution=1),
  {"id": "k-ram-continuity-terrace", "app": "character", "values": {"reference": "@case:k-ram-back-a", "seed": 14,
   "scene": "the same man, same hair, costume and bow, now standing seen from behind on a high stone palace terrace "
            "overlooking an ancient city at sunrise, face turned away"}},
  {"id": "k-ram-continuity-river", "app": "character", "values": {"reference": "@case:k-ram-back-a", "seed": 15,
   "scene": "the same man, same hair, costume and bow, walking away from camera along a misty riverbank with reeds, face not visible"}},
  # 2 extreme macro of the golden sculpted eye
  still("k-eye-macro-a", "Extreme macro of a single carved eye on a colossal antique repoussé gold relief of Shri Ram, hand-beaten gold "
        "with visible tool marks, fire-gilt patina, darkened recesses and worn high points, a calm compassionate almond-shaped eye "
        "with a long lid line, a single tiny diya flame reflected in the metal, black void around", 21,
        lens="extreme macro detail", focal="a standard 50mm perspective", aperture="aperture f/1.4, shallow depth of field, creamy bokeh",
        lighting="low-key lighting, mostly shadow, one small key light"),
  still("k-eye-macro-b", "Extreme macro of a single carved eye on a colossal antique repoussé gold relief of Shri Ram, hand-beaten gold "
        "with visible tool marks, fire-gilt patina, darkened recesses and worn high points, a calm compassionate almond-shaped eye "
        "with a long lid line, a single tiny diya flame reflected in the metal, black void around", 22,
        lens="extreme macro detail", focal="a standard 50mm perspective", aperture="aperture f/1.4, shallow depth of field, creamy bokeh",
        lighting="low-key lighting, mostly shadow, one small key light"),
  # 3 monumental golden relief wall
  still("k-relief-wall-a", "A colossal wall of antique repoussé gold relief set in dark stone, tiers of carved figures in procession "
        "telling the Ramayana: royal court, forest exile, a great river, an army of vanaras carrying boulders, all in gold; "
        "hand-beaten metal with tool marks and fire-gilt patina, worn high points, darkened recesses, stone joints; "
        "one small clay diya burning on the stone floor at the bottom gives the scale, the wall is forty times human height, "
        "cold moonlight grazing from above, dust in the air", 31, focal="a wide-angle 14mm perspective",
        aperture="aperture f/11, deep focus clarity, sharp foreground to background", lighting="lit only by practical lamps visible in the scene"),
  still("k-relief-wall-b", "A colossal wall of antique repoussé gold relief set in dark stone, tiers of carved figures in procession "
        "telling the Ramayana; hand-beaten metal with tool marks and fire-gilt patina; one small clay diya on the floor gives the scale, "
        "the wall is forty times human height, a sweeping warm flame light rakes across the gold from the left, dust in the air", 32,
        focal="a wide-angle 14mm perspective", aperture="aperture f/11, deep focus clarity, sharp foreground to background",
        lighting="low-key lighting, mostly shadow, one small key light"),
  # 4 gold-to-water Sarayu: first and last frame, same composition
  still("k-sarayu-gold", "A carved panel of an antique repoussé gold relief showing a wide slow river with stylised waves, sandbanks, "
        "reeds and two small wooden boats, all in hand-beaten gold with tool marks and dark recesses, seen straight on, "
        "low raking warm light", 41, focal="a standard 50mm perspective", lighting="low-key lighting, mostly shadow, one small key light"),
  still("k-sarayu-real", "A wide slow river at pre-dawn with sandbanks, tall reeds, low mist on the water and two small ancient wooden boats, "
        "no modern buildings, no ghats, no electric light; first gold light touching the mist, same composition as a frieze, seen straight on", 41,
        focal="a standard 50mm perspective", palette="cold blue and steel-gray tones", lighting="cinematic lighting"),
  # 5 ancient Ayodhya cinematic reveal
  still("k-ayodhya-a", "Monumental reveal of ancient Ayodhya, capital of Kosala, on a raised terrace above a wide river: a city of timber, "
        "brick and carved stone, layered gateways, palace courts and gardens, banners of varied colours with an abstract sun, "
        "full clear morning sun, birds, no modern temple, no saffron flag crowds, no Mughal or colonial forms", 51,
        focal="a wide-angle 14mm perspective", aperture="aperture f/11, deep focus clarity, sharp foreground to background",
        palette="natural color science", lighting="cinematic lighting"),
  still("k-ayodhya-b", "Monumental reveal of ancient Ayodhya, capital of Kosala, on a raised terrace above a wide river: a city of timber, "
        "brick and carved stone, layered gateways, palace courts and gardens, banners with an abstract sun, full clear morning sun, "
        "seen from a high palace terrace where a tiny distant figure with a bow stands at the parapet, his back to us", 52,
        focal="a dynamic wide 24mm perspective", aperture="aperture f/11, deep focus clarity, sharp foreground to background",
        palette="natural color science", lighting="cinematic lighting"),
  # 6 gold sculpture into living Ram: first and last frame, identical pose
  still("k-ram-gold", "A life-size figure of Shri Ram in antique repoussé gold relief, seen from behind, drawing a great longbow upward "
        "toward a stormy sky, matted jata hair, bark garments, quiver on his back, every detail hand-beaten gold with tool marks "
        "and dark recesses, standing out from a dark stone wall", 61, lighting="a strong light behind the subject, a glowing rim and flare"),
  still("k-ram-living", RAM_EXILE + ", seen from behind, drawing the great longbow upward toward a stormy sky in exactly the same pose, "
        "wind in his hair, against dark storm clouds lit from behind", 61, lighting="a strong light behind the subject, a glowing rim and flare"),
  # 7 living eyes (the 0:56 link): eyes only, never the full face
  still("k-eyes-living", "Extreme close-up of only the eyes of a young man with dark syama skin, calm, compassionate and resolute, "
        "warm diya light flickering on the skin, natural skin texture and fine lashes, the rest of the face in deep shadow, "
        "one simple vertical tilak just visible at the top of frame", 71, lens="extreme macro detail",
        focal="a classic 85mm portrait perspective", aperture="aperture f/1.4, shallow depth of field, creamy bokeh",
        lighting="low-key lighting, mostly shadow, one small key light"),
  # 8 Hanuman movement and anatomy
  still("k-hanuman-ridge", "Hanuman, son of Vayu, a powerful and devoted vanara warrior of the Valmiki Ramayana, anatomically credible "
        "primate-human form with a strong muscular body, a long tail and a calm noble face, holding an iron club, crouched on a rocky ridge "
        "against a monumental mountain landscape before the leap, wind and storm light, never comic, not a cartoon", 81,
        focal="a dynamic wide 24mm perspective", palette="earthy ochre, olive and rust tones",
        lighting="a strong light behind the subject, a glowing rim and flare"),
]
I2V_LTX = lambda id_, src, prompt, seed: {"id": id_, "app": "video", "values": {"image": f"@case:{src}", "prompt": prompt,
          "duration": 5, "enhance": False, "aspect": "9:16 (Portrait Widescreen)", "seed": seed}}
I2V_WAN = lambda id_, src, prompt, seed, fast=True: {"id": id_, "app": "wan22-i2v", "values": {"image": f"@case:{src}", "prompt": prompt,
          "enable_4steps_lora": fast, "width": 720, "height": 1280, "duration": 5, "fps": 16, "seed": seed}}
FLF_WAN = lambda id_, a, b, prompt, seed, w=720, h=1280: {"id": id_, "app": "wan22-flf", "values": {"image": f"@case:{a}", "image2": f"@case:{b}",
          "prompt": prompt, "width": w, "height": h, "frames": 81, "seed": seed}}
FLF_LTX = lambda id_, a, b, prompt, seed: {"id": id_, "app": "transitions", "values": {"first": f"@case:{a}", "last": f"@case:{b}",
          "prompt": prompt, "duration": 5, "seed": seed}}
P_EYE = "Static extreme macro, the gold eye does not move; a diya flame flickers in its reflection, slow drift of dust, very slow push in."
P_WALL = "Slow monumental crane up the gold relief wall, the diya flame flickers below, dust drifts through moonlight, nothing on the wall moves."
P_SARAYU = ("The hand-beaten gold of the carved river melts into real water: the gold waves become flowing water, the reeds sway, mist rises, "
            "the gold sheen fades to pre-dawn blue, continuous single shot, camera still.")
P_AYO = "Slow aerial drift forward over ancient Ayodhya in morning sun, banners stir in the wind, birds cross, gentle parallax."
P_RAM = ("The gold relief figure comes alive: gold turns to real skin, hair and bark cloth from the shoulders down, the wind lifts his hair, "
         "he draws the bow fully, seen from behind, storm light, continuous single shot.")
P_EYES = "The eyes slowly open fully and look ahead with calm resolve, a natural blink, diya light flickers, no other movement."
P_HAN = "Hanuman rises from his crouch and leaps powerfully off the ridge into the air, tail streaming, slow motion, the camera tilts up to follow."
cases += [
  I2V_LTX("v-eye-ltx", "k-eye-macro-a", P_EYE, 101),
  I2V_LTX("v-wall-ltx", "k-relief-wall-a", P_WALL, 102),
  I2V_LTX("v-ayodhya-ltx", "k-ayodhya-a", P_AYO, 103),
  I2V_LTX("v-eyes-ltx", "k-eyes-living", P_EYES, 104),
  I2V_LTX("v-hanuman-ltx", "k-hanuman-ridge", P_HAN, 105),
  FLF_LTX("v-sarayu-ltx-flf", "k-sarayu-gold", "k-sarayu-real", P_SARAYU, 106),
  FLF_LTX("v-ramgold-ltx-flf", "k-ram-gold", "k-ram-living", P_RAM, 107),
  I2V_WAN("v-eye-wan4", "k-eye-macro-a", P_EYE, 201),
  I2V_WAN("v-ayodhya-wan4", "k-ayodhya-a", P_AYO, 202),
  I2V_WAN("v-eyes-wan4", "k-eyes-living", P_EYES, 203),
  I2V_WAN("v-hanuman-wan4", "k-hanuman-ridge", P_HAN, 204),
  FLF_WAN("v-sarayu-wan-flf", "k-sarayu-gold", "k-sarayu-real", P_SARAYU, 301, 544, 960),
  FLF_WAN("v-ramgold-wan-flf", "k-ram-gold", "k-ram-living", P_RAM, 302),
  {"id": "v-wall-wancam", "app": "camera-moves", "values": {"image": "@case:k-relief-wall-a", "prompt": P_WALL, "camera": "Pan Up",
   "speed": 1.0, "width": 480, "height": 832, "frames": 81, "seed": 401}},
  {"id": "v-eye-seedvr2", "app": "upscale-video", "values": {"clip": "@case:v-eye-ltx", "seed": 501}},
]
# Apache-2.0-only path: the same stills on Z-Image Turbo, and one Wan 2.2 clip from it, so a
# fully Apache chain (no FLUX or LTX community licence) is judged next to the others.
ZSTYLE = "Cinematic film still shot on large-format 70mm film, warm amber and brown tones, vertical frame. "
for src, new, seed in [("k-eye-macro-a", "z-eye-macro", 601), ("k-relief-wall-a", "z-relief-wall", 602),
                       ("k-ayodhya-a", "z-ayodhya", 603), ("k-ram-back-a", "z-ram-back", 604)]:
    prompt = next(c for c in cases if c["id"] == src)["values"]["prompt"]
    cases.append({"id": new, "app": "z-image", "values": {"prompt": ZSTYLE + prompt, "width": 768, "height": 1280,
                                                          "steps": 8, "seed": seed}})
cases.append(I2V_WAN("v-eye-wan4-apache", "z-eye-macro", P_EYE, 205))
json.dump({"_about": "अयोध्या open-source benchmark, round 1 (" + str(len(cases)) + " cases). Generated by bench/round1.py.",
           "cases": cases}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(cases), "cases ->", OUT)
