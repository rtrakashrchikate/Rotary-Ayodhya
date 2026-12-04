"""GPU-hour and cost model for the 15-video campaign (the user's list of 4 Dec 2026, one footage library). Every assumption is a named number below; change it here.
Usage: python3 -I tools/campaign_compute.py  -> prints the scenarios and writes data/campaign_compute.json
Sources for speeds and prices are listed in OPEN_SOURCE_STUDIO.md. Nothing here has been measured by us yet:
the bake-off (section 7 of the report) replaces these planning figures with our own timings."""
import json, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --- the slate: the 15 videos the user set on 4 Dec 2026 (length s, NEW generated seconds) ---
# One reusable footage library feeds every video: each shot is generated once and recut, so a video only
# adds the seconds no earlier video already holds. Countdown and booking reels are recuts plus Marathi
# typography (Remotion), and the cause film uses the club's own photographs, so they add no generation.
SLATE = [
    ("01 The Awakening", 10, 10), ("02 अयोध्या title reveal", 15, 5), ("03 Official cinematic teaser", 90, 70),
    ("04 Shri Ram glimpse", 25, 15), ("05 Sita glimpse", 25, 20), ("06 Hanuman glimpse", 25, 15),
    ("07 Kingdom of Ayodhya", 20, 10), ("08 Official theatrical trailer", 60, 25), ("09 Scale of the महानाट्य", 30, 10),
    ("10 Rotary and the charitable cause", 30, 5), ("11 पुणेकरांनो, सज्ज व्हा!", 20, 5), ("12 Bookings open", 15, 0),
    ("13 Seven days to go", 15, 0), ("14 Tomorrow", 15, 0), ("15 Event day", 10, 0),
]
CLIP_S = 5                     # one generated clip covers 5 s of final picture (6 s generated with handles)
# --- minutes of GPU per take (planning figures) ---
LTX_DRAFT_MIN_L40S = 2.0       # LTX-2.5 distilled i2v, Freefield measured ~64-100 s per clip on L40S
WAN_FAST_MIN_L40S = 6.0        # Wan 2.2 A14B + lightx2v 4-step, Freefield camera-moves measured 364 s on a 24 GB-capped L40S
WAN_FULL_MIN_H100 = 18.0       # Wan 2.2 A14B full steps 720p, reported ~17.4 min on one H100
UPSCALE_MIN_L40S = 10.0        # SeedVR2 video upscale, Freefield measured 563 s on a 24 GB-capped L40S
IMAGE_MIN_L40S = 0.5           # FLUX Klein / Qwen-Image still, Freefield measured 7-50 s
EDIT_MIN_L40S = 1.0            # Qwen-Image-Edit angles / relight, measured 35-46 s
# --- takes ---
LTX_TAKES, WAN_FAST_TAKES, WAN_FULL_TAKES = 8, 4, 3
HERO_SHARE = 0.40              # share of clips that get full-quality Wan finals
UPSCALE_PASSES = 1.5
IMAGES, EDITS = 1500, 300
LORAS, LORA_H_H100 = 6, 3.0    # Ram, Sita, Lakshman, Hanuman, Vanara elder, gold-relief style (optional)
AUDIO_H_L40S = 2.0             # temp SFX / music sketches only
OVERHEAD = 1.35                # downloads, cold starts, failed runs, idle time
STORAGE_USD = 21               # ~150 GB volume for ~2 months
RESERVE = 0.30                 # reserve = 30 % of total (total = subtotal / 0.7), as in our credit budgets
# --- prices, USD per hour (Nov-Dec 2026 snapshots; check before renting) ---
PRICES = {"Vast.ai median": (0.80, 1.93), "RunPod Community": (0.79, 2.69), "Modal": (1.95, 3.95)}
# --- Higgsfield comparison: credits per final generated second, from our 90 s estimate (4,736.1 / 70) ---
HF_CREDITS_PER_S = 4736.1 / 70

new_s = sum(n for _, _, n in SLATE)
run_s = sum(l for _, l, _ in SLATE)
clips = new_s / CLIP_S
l40s = (clips * LTX_TAKES * LTX_DRAFT_MIN_L40S + clips * WAN_FAST_TAKES * WAN_FAST_MIN_L40S
        + clips * UPSCALE_PASSES * UPSCALE_MIN_L40S + IMAGES * IMAGE_MIN_L40S + EDITS * EDIT_MIN_L40S) / 60 + AUDIO_H_L40S
h100 = clips * HERO_SHARE * WAN_FULL_TAKES * WAN_FULL_MIN_H100 / 60 + LORAS * LORA_H_H100
l40s, h100 = l40s * OVERHEAD, h100 * OVERHEAD
out = {"videos": len(SLATE), "total_runtime_s": run_s, "new_generated_seconds": new_s, "clips": clips, "l40s_hours": round(l40s, 1), "h100_hours": round(h100, 1), "B": {}}
for name, (pl, ph) in PRICES.items():
    sub = l40s * pl + h100 * ph + STORAGE_USD
    out["B"][name] = {"subtotal": round(sub), "with_reserve": round(sub / (1 - RESERVE))}
# Scenario A: free compute between 4 Dec and ~20 Jan (7 weeks)
KAGGLE_T4_H, T4_PER_L40S = 30 * 7, 6.0        # ~30 h/week of 2xT4; one L40S hour ~ 6 T4 hours for these models (estimate)
MODAL_FREE_USD = 30 * 2
free_l40s_eq = KAGGLE_T4_H / T4_PER_L40S + MODAL_FREE_USD / PRICES["Modal"][0]
need_l40s_eq = l40s + h100 * 2.0               # one H100 hour ~ two L40S hours
out["A"] = {"free_l40s_equiv_hours": round(free_l40s_eq), "needed_l40s_equiv_hours": round(need_l40s_eq),
            "share_covered": round(free_l40s_eq / need_l40s_eq, 2)}
# Scenario C: Higgsfield for human-motion and face hero shots only
C_SHARE = 0.25
hf_credits = new_s * C_SHARE * HF_CREDITS_PER_S
gpu_c = {k: round(v["subtotal"] * (1 - C_SHARE) - 0) for k, v in out["B"].items()}
out["C"] = {"higgsfield_share_of_seconds": C_SHARE, "higgsfield_credits_incl_reserve": round(hf_credits),
            "higgsfield_usd": "Ultra monthly x2 = $228 for 6,000 credits", "gpu_usd_subtotal": gpu_c}
out["higgsfield_only"] = {"credits_incl_reserve": round(new_s * HF_CREDITS_PER_S),
                          "usd": "Ultra annual $540 (36,000 credits) or ~6 months Ultra monthly (~$750)"}
json.dump(out, open(os.path.join(HERE, "data", "campaign_compute.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
