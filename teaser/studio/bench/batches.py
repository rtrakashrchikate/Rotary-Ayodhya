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

for name, cases in [("cases.b0.json", b0), ("cases.b1.json", b1)]:
    json.dump({"_about": "Generated by bench/batches.py", "cases": cases},
              open(os.path.join(HERE, name), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(cases), "cases ->", name)
