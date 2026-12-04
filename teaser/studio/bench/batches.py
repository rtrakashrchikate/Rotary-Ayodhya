"""Controlled batches for the US$7 benchmark (approved 4 Dec 2026). Apache-2.0 models first.
Prompts come from cases.round1.json (written by round1.py), so the two stay in step.
    python3 -I teaser/studio/bench/batches.py   -> cases.b0.json (smoke), cases.b1.json (keyframes and edits)
Later batches are written only after the outputs of the one before have been inspected."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R1 = {c["id"]: c for c in json.load(open(os.path.join(HERE, "cases.round1.json"), encoding="utf-8"))["cases"]}
STYLE = "Cinematic film still shot on large-format 70mm film, warm amber and brown tones, vertical frame. "


def prompt(cid):
    return R1[cid]["values"]["prompt"]


def z(cid, src, seed, w=768, h=1280):
    """Z-Image Turbo still (Apache-2.0) from a round-1 prompt."""
    return {"id": cid, "app": "z-image", "values": {"prompt": STYLE + prompt(src), "width": w, "height": h,
                                                   "steps": 8, "seed": seed}}


def edit(cid, src, instruction, seed):
    """Qwen-Image-Edit 2509 + Lightning 4-step (Apache-2.0): change the content, keep the composition."""
    return {"id": cid, "app": "qwen-edit", "values": {"image": "@case:" + src, "prompt": instruction,
                                                     "enable_lightning_lora": True, "steps_fast": 4, "seed": seed}}


def wan(cid, src, motion, seed, w=720, h=1280):
    """Wan 2.2 image-to-video, Lightning 4-step (Apache-2.0)."""
    return {"id": cid, "app": "wan22-i2v", "values": {"image": "@case:" + src, "prompt": motion,
                                                     "enable_4steps_lora": True, "width": w, "height": h,
                                                     "duration": 5, "fps": 16, "seed": seed}}


P_EYE = R1["v-eye-wan4"]["values"]["prompt"]
KEEP = (" Keep exactly the same composition, framing, camera angle, pose and lighting. "
        "No text, no logos, photoreal.")

# Batch 0, smoke test (limit US$0.40): one still and one short clip, the Apache chain end to end.
b0 = [z("z-eye-macro", "k-eye-macro-a", 601),
      wan("v-eye-smoke", "z-eye-macro", P_EYE, 701, w=480, h=832)]

# Batch 1, keyframes and edits (limit US$1.00): character designs, the 8 priority subjects as stills,
# composition-locked gold-to-life edits and costume continuity edits.
b1 = [
    # Shri Ram character design: four takes of the rear three-quarter hero view and an internal sheet
    z("z-ram-back-1", "k-ram-back-a", 611), z("z-ram-back-2", "k-ram-back-a", 612),
    z("z-ram-back-3", "k-ram-back-a", 613), z("z-ram-back-4", "k-ram-back-a", 614),
    z("z-ram-sheet", "k-ram-sheet", 615, w=1536, h=1024),
    # continuity: the same figure moved to new settings by editing, not by regenerating
    edit("e-ram-terrace", "z-ram-back-1",
         "Place this same man, with identical hair, costume, bow and quiver, standing seen from behind on a high stone "
         "palace terrace at sunrise overlooking an ancient city of stone and timber. His face stays turned away. "
         "No text, no logos, photoreal.", 616),
    edit("e-ram-river", "z-ram-back-1",
         "Place this same man, with identical hair, costume, bow and quiver, walking away from camera along a misty "
         "riverbank with tall reeds at dawn. His face is not visible. No text, no logos, photoreal.", 617),
    # priority subjects
    # smoke-test lesson: Z-Image painted a living eye into the gold; ask for an all-gold carved eye, then bring it
    # to life by a composition-locked edit, giving a first/last-frame pair for the Awakening
    {"id": "z-eye-gold", "app": "z-image", "values": {"prompt": STYLE + "Extreme macro of one carved eye on a colossal "
     "antique repoussé gold relief sculpture: the eyeball, iris and lids are all hammered gold metal with no paint and no "
     "colour, calm almond-shaped eye with a long lid line, visible tool marks, fire-gilt patina, dark recesses, a single "
     "tiny diya flame reflected on the gold, black void around. No text, no logos.", "width": 768, "height": 1280,
     "steps": 8, "seed": 621}},
    edit("e-eye-living", "z-eye-gold",
         "Bring the eye to life: the gold eyeball and iris become a living human eye with a dark brown iris and a moist "
         "surface reflecting a small diya flame, the gold lids and surrounding face stay gold metal." + KEEP, 622),
    z("z-wall-1", "k-relief-wall-a", 631), z("z-wall-2", "k-relief-wall-b", 632),
    z("z-sarayu-gold", "k-sarayu-gold", 641),
    z("z-ayodhya-1", "k-ayodhya-a", 651), z("z-ayodhya-2", "k-ayodhya-b", 652),
    z("z-ram-gold", "k-ram-gold", 661),
    z("z-eyes-living", "k-eyes-living", 671),
    z("z-hanuman-1", "k-hanuman-ridge", 681), z("z-hanuman-2", "k-hanuman-ridge", 682),
    # gold to life, composition locked: these pairs become first and last frames for Wan in batch 2
    edit("e-sarayu-real", "z-sarayu-gold",
         "Turn the gold relief into the real scene it depicts: a wide slow river of real water at pre-dawn with low mist, "
         "real sandbanks, tall green reeds and two small ancient wooden boats." + KEEP, 642),
    edit("e-ram-living", "z-ram-gold",
         "Turn the gold sculpture into a living man of flesh: dark syama skin, real black matted hair, bark-fibre cloth, "
         "a wooden bow; his face stays turned away from the camera." + KEEP, 662),
]


B1 = "ci-B1-47295127792"


def flf(cid, first, last, motion, seed, w=544, h=960):
    """Wan 2.2 first/last-frame (Apache-2.0), full 20 steps: a gold-to-life transformation between two locked frames."""
    return {"id": cid, "app": "wan22-flf", "values": {"image": "lab:" + first, "image2": "lab:" + last,
                                                     "prompt": motion, "width": w, "height": h, "frames": 81,
                                                     "seed": seed}}


def wan_a(cid, asset, motion, seed, w=720, h=1280):
    c = wan(cid, "x", motion, seed, w, h)
    c["values"]["image"] = "lab:" + asset
    return c


# Batch 2 (limit US$2.00), after inspecting batch 1 on 4 Dec. Approved keyframes are read from the Modal
# volume (lab:<run_id>/<case>), so nothing is regenerated and no image enters the public repo. Inspection notes are in results/ci-B1-47295127792/REVIEW.md.
SYAMA = ("Shri Ram of the Valmiki Ramayana in forest exile: a young prince with a very dark syama complexion, "
         "deep blue-black skin tone, lean heroic build, long matted jata hair tied up in a topknot, simple bark-fibre "
         "garments in earthy brown, a great wooden longbow in his left hand and a quiver of arrows on his back")
AYO = ("Ancient Ayodhya of the Ramayana seen at golden dawn from a high palace balcony: a vast city of carved sandstone "
       "and dark timber palaces with sloping tiled roofs, stepped stone towers and courtyards, great city walls and "
       "gateways, the wide Sarayu river beside it with sandbanks and no buildings on its banks, morning mist and "
       "smoke from hearths. An ancient city three thousand years ago: no modern buildings, no domes, no flags, no "
       "banners, no electric lights, no cars, no people in modern dress, no text.")
HAN = ("Hanuman of the Valmiki Ramayana, a mighty vanara warrior of immense strength and devotion, realistic "
       "athletic primate anatomy, reddish-brown fur, a noble calm face, a long tail, crouched on a rocky mountain "
       "ridge ready to leap, holding a traditional gada: a long wooden-handled mace with one large round fluted "
       "metal head at the top, storm clouds, epic scale. Not cartoon, not comic, not a hammer.")
b2 = [
    # gold to life, motion between two locked frames
    flf("f-eye-awaken", B1 + "/z-eye-gold", B1 + "/e-eye-living",
        "Extreme macro: the hammered gold eye slowly comes alive, the gold iris turns into a living dark brown eye "
        "with a moist surface, a diya flame flickers in the reflection, the gold lids and face stay metal, "
        "very slow push-in, single continuous shot.", 801),
    flf("f-ram-relief", B1 + "/z-ram-gold", B1 + "/e-ram-living",
        "The gold relief figure of Shri Ram comes alive: gold turns to dark syama skin, real hair and bark cloth, "
        "he draws the bowstring fully, the gold panel around him stays metal, warm flickering light, "
        "single continuous shot.", 802),
    # camera movement on approved keyframes (4-step, 720x1280)
    wan_a("v-wall-push", B1 + "/z-wall-2", "Slow steady camera push toward the colossal gold relief wall, "
          "the diya flame on the floor flickers, dust drifts through the air, light glints across the gold.", 811),
    wan_a("v-ram-wind", B1 + "/z-ram-back-1", "Wind lifts his long hair and the bark cloth, he slowly raises the "
          "great bow, the camera slowly arcs around him from behind, morning mist moves in the valley; his face "
          "stays turned away.", 812),
    # corrected stills (failed review): ancient Ayodhya, Hanuman's gada, eyes only, darker syama complexion
    {"id": "z-ayodhya-3", "app": "z-image", "values": {"prompt": STYLE + AYO, "width": 768, "height": 1280, "steps": 8, "seed": 821}},
    {"id": "z-ayodhya-4", "app": "z-image", "values": {"prompt": STYLE + AYO, "width": 768, "height": 1280, "steps": 8, "seed": 822}},
    {"id": "z-hanuman-3", "app": "z-image", "values": {"prompt": STYLE + HAN, "width": 768, "height": 1280, "steps": 8, "seed": 831}},
    {"id": "z-hanuman-4", "app": "z-image", "values": {"prompt": STYLE + HAN, "width": 768, "height": 1280, "steps": 8, "seed": 832}},
    {"id": "z-eyes-crop", "app": "z-image", "values": {"prompt": STYLE + "Extreme close-up crop of only a pair of "
     "calm compassionate dark eyes and eyebrows of a young man with very dark syama skin, a simple vertical tilak "
     "between the brows, framed from the eyebrows to just below the eyes, nose and mouth outside the frame, diya "
     "light flickering on the skin. No text.", "width": 1280, "height": 768, "steps": 8, "seed": 841}},
    {"id": "z-ram-syama-1", "app": "z-image", "values": {"prompt": STYLE + SYAMA + ", seen from behind in rear "
     "three-quarter view, standing on a rock above a misty forest valley at dawn, face turned away. No text.",
     "width": 768, "height": 1280, "steps": 8, "seed": 611}},
    {"id": "z-ram-syama-2", "app": "z-image", "values": {"prompt": STYLE + SYAMA + ", seen from behind in rear "
     "three-quarter view, standing on a rock above a misty forest valley at dawn, face turned away. No text.",
     "width": 768, "height": 1280, "steps": 8, "seed": 612}},
    wan_a("v-ram-river", B1 + "/e-ram-river", "He walks slowly away from the camera into the mist along the "
          "riverbank, reeds sway in the breeze, the camera follows gently.", 813),
]

# Batch 3 (written after inspecting batch 2): the Sarayu transformation, moved out of batch 2 to fit its limit.
b3 = [
    flf("f-sarayu", B1 + "/z-sarayu-gold", B1 + "/e-sarayu-real",
        "The gold relief river melts into real flowing water: hammered gold waves become moving water, reeds sway, "
        "mist drifts, the boats float, pre-dawn light, single continuous shot.", 803),
]
for name, cases in [("cases.b0.json", b0), ("cases.b1.json", b1), ("cases.b2.json", b2), ("cases.b3.json", b3)]:
    json.dump({"_about": "Generated by bench/batches.py", "cases": cases},
              open(os.path.join(HERE, name), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(cases), "cases ->", name)
