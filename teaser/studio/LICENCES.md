# Checkpoint licences for promotional use

Checked 4 Dec 2026 against the Hugging Face model cards (`cardData.license`) and, for the two community
licences, the licence texts themselves. This covers every weight file the round-1 benchmark downloads
(`modal/ayodhya_lab.py` lists them from the apps). It is a working summary, not legal advice: the two
questions at the end need the club's answer before any FLUX or LTX output is published.

| Files | Repository (and upstream) | Licence | Promotional use of outputs |
| --- | --- | --- | --- |
| Wan 2.2 I2V A14B high and low noise, fp8 | Comfy-Org/Wan_2.2_ComfyUI_Repackaged (Wan-AI/Wan2.2-I2V-A14B) | Apache-2.0 | Yes |
| Wan 2.2 Fun Camera A14B, fp8 | same repackage (alibaba-pai/Wan2.2-Fun-A14B-Control-Camera) | Apache-2.0 | Yes |
| Wan 2.2 Lightning 4-step LoRAs | same repackage (lightx2v/Wan2.2-Lightning) | Apache-2.0 | Yes |
| Wan VAE, UMT5-XXL text encoder | Comfy-Org/Wan_2.2_ComfyUI_Repackaged, Comfy-Org/Wan_2.1_ComfyUI_repackaged | Apache-2.0 | Yes |
| SeedVR2 3B upscaler and VAE | Comfy-Org/SeedVR2 (ByteDance-Seed/SeedVR2-3B) | Apache-2.0 | Yes |
| Z-Image Turbo | Comfy-Org/z_image_turbo (Tongyi-MAI/Z-Image-Turbo) | Apache-2.0 | Yes |
| Gemma 4 E2B text encoder | Comfy-Org/gemma-4 (google/gemma-4-E2B-it) | Apache-2.0 | Yes |
| LTX-2.3 transition LoRA | joyfox/LTX-2.3-Transition-LORA | Apache-2.0 (the LoRA itself; it runs on LTX, below) | Yes |
| FLUX 3 Image Klein, Qwen3-VL encoder, FLUX 2 VAE | black-forest-labs/flux-3-image-klein-comfy (gated) | FLUX Kommunity License v1.0 | Conditional (see below) |
| LTX-2.5 22B distilled, Gemma 4 12B encoder, VAEs, upscaler | Lightricks/LTX-2.5 (gated) | LTX-2.x Community License (11 Aug 2026, amended 11 Nov 2026) | Conditional (see below) |

**FLUX Kommunity License.** Outputs may be used commercially only by a "Qualifying User": gross annualised
revenue below US$5,000,000, **counted together with affiliates**. Use "by any charitable organization for
charitable purposes" also counts as non-commercial. Two conditions apply to any published output:
- content filtering, or a review of every output before distribution (our QC and cultural review cover this);
- an AI-generation disclosure where the law requires one.

There is no trademark licence.

**LTX-2.x Community License.** Free for any purpose unless the entity has annual revenue of US$10,000,000
or more. The revenue is again counted with "all subsidiaries, affiliates, and companies under common
Control". Above the threshold, a paid licence is needed for anything beyond non-commercial use. The
licence also carries use restrictions (Attachment A) that must be kept.

## Questions for the club before publishing FLUX or LTX output

1. **Who is the licensee?** That is whoever runs the models: the club itself, or a member or vendor
   producing for it.
2. **Does the revenue test count Rotary International or the district?** If they count as "affiliates"
   of the club, both thresholds would be exceeded. If so, use only the Apache-2.0 chain:
   - Z-Image Turbo or Qwen-Image for stills;
   - Wan 2.2 for motion;
   - SeedVR2 for upscaling.

   Round 1 tests that chain on its own (`z-*` and `v-eye-wan4-apache`) so the quality cost of the
   choice is known.

Remotion (titles and assembly) is free for non-profits under its own licence; it is not a model.
