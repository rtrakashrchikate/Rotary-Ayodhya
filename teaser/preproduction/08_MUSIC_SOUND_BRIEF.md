# 08 — Original music and sound design brief (Gate 1b, 4 Dec 2026)

Owner: sound director. Source timeline: `preproduction/data/shots.json` (Gate 1b). Canon is unchanged.
This brief proposes timing nudges (section 6). The editor and the ECD apply them to `shots.json`,
not this document. Nothing here is a purchase or a generation job. Every paid job waits for the
user's approval of provider and cost (decision G7 is still open).

## 1. Concept: "the bronze remembers"

The score starts as **metal**: struck bronze, the shankh, a temple bell. It becomes **breath and
voice**: shehnai, bansuri, choir. Then it becomes **body**: dhol, low drums and the full orchestra.
This follows the picture, where gold relief turns into the living world. The film's key sounds come
back changed. The bronze tone at 0:00 returns as the title bell at 70.0. The shankh at 2.5 returns as
the tail at 89.4.

Silence counts as an instrument. It is used three times on purpose: at the 15.0 cut, at 54–56 and
at 68–70. Each time, it sets up the next arrival. Every level of the score is spent once.

Tonal plan (composer confirms with the shehnai player): one fixed Sa (D or C#, to suit the shehnai).
Dawn-raga colour (Bhairav: komal re, komal dha) at 10–15 and 62–68; pentatonic forest (Bhupali,
bansuri); 27–33 drifts off the tonic; the war is built on Sa–Pa; the title resolves to open Sa–Pa–Sa.
The "wrong chime" at 24.0 is a quarter-tone sharp of Sa: the deer is maya, and the ear should feel it
before the eye does.

## 2. Instrumentation

| Family | Instruments | Source | Notes |
| --- | --- | --- | --- |
| Orchestra | Strings (low divisi, cello and bass ostinato), low brass (horns, trombones, tuba), timpani | Composed; real players or a cleared sample library for the master; AI temp only if G7 is approved | Brass is held back until 46.0 |
| Percussion | Dhol, taiko-style low drums, a struck bronze plate or gong | **Recorded live** (dhol); library or recorded (taiko-style) | The dhol plays a slow war pulse, **not** the festive Pune dhol-tasha pathak groove |
| Melody | **Live shehnai** (10, 62); bansuri (20) | Recorded session | Short phrases, written into the gaps between VO lines |
| Sacred | **Shankh** (2.5, 89.4); temple bells (10, far); one brass bell (70.0); tanpura (56) | Recorded | Record 6–10 shankh takes; a blown conch's length cannot be fixed in advance |
| Voices | Low male choir: whisper and hum | Recorded ensemble (6–8 voices) | Sings **only** the vetted verse रामो विग्रहवान् धर्मः (Valmiki, public domain) or wordless vowels (aa, oo, mm) |

Not allowed: any bhajan, aarti, film song, or existing chant arrangement. No crowd slogans or chants
of any kind, including devotional cries that are also used as political slogans. No "sound-alike"
of any film score. AI prompts never name a composer, a film or a song.

## 3. Five-level dynamic map

Targets are short-term loudness (LUFS-S, 3 s window) in the -14 LUFS social mix. "Silence" means the
room tone of a vast space at -45 LUFS-S or quieter. It is never digital black; that comes only at
90.0.

| Level | What plays | Times in the cut (s) | Target LUFS-S |
| --- | --- | --- | --- |
| 0 | Silence or a single foley sound | 15.0–15.9 (metal on stone only); 27.0–33.0 (sound drains to near zero); 54.0–56.0; 68.0–70.0 | ≤ -40 |
| 1 | Struck bronze, breath, tanpura, low drone | 0.0–2.5; 56.0–62.0; 78.0–85.0 | -32 to -26 |
| 2 | Shankh, single solo instruments (bansuri, chime, choir whisper) | 2.5–10.0; 16.0–27.0; 33.0–40.0 | -24 to -19 |
| 3 | Strings, shehnai, choir, bells | 10.0–15.0; 62.0–68.0; the title sustain 71–78 | -18 to -15 |
| 4 | Dhol and war drums, then the brass build | 40.0–50.5 (rising) | -14 to -11 |
| 5 | Full tutti, **once only** | 50.5–54.0 | -10 to -8 |
| Single hit | One orchestral chord and one bell, after 2 s of silence | 70.0 (decays into level 3) | about 1 LU under the level 5 peak; it feels bigger because of the silence before it |

Narration sits at -18 to -16 LUFS-S. Beds run 8–10 LU under it. F12 is full voice, around -15.

## 4. Cue sheet

"Nudge" is the change this brief proposes to `shots.json` (section 6). "—" means the time stays.

| ID | Time (s) | Nudge | Cue | Instruments / sources | Level | Purpose |
| --- | --- | --- | --- | --- | --- | --- |
| A01 | 0.0 | — | Bronze tone | Struck bronze plate. Sub fundamental **plus** 300 Hz–3 kHz overtones | 1 | Hook. It has to read on a phone speaker |
| A02 | 2.5 | Call 2.5–3.6, then the tail ducked 12 dB | Shankh | Live shankh, mono, short reverb | 2 | Announces the epic as the camera pulls back |
| A03 | 6.0 | — | Metal ring into water | Recorded bowl ring, crossfaded into recorded lapping water | 2 | Relief-to-life no. 1 heard as sound |
| A04 | 10.0 | Shehnai phrase 10.0–10.8, in the clear | Strings + shehnai | Strings, live shehnai, far temple bells | 3 | Ayodhya: the world worth defending |
| A05 | 15.0 | VO and reverb must clear by 14.8 | Silence cut | Ornaments touching stone (foley) | 0 | Renunciation, the first wound |
| A06 | 20.0 | — | Bansuri | Bansuri, forest air (birds sparse) | 2 | Loyalty, beauty |
| A07 | 24.0 | — | Wrong chime | Detuned bell (quarter-tone sharp) and a reversed swell | 2 | The golden deer is a lie |
| A08 | 27.0 | — | Sound drains | Low-pass and spectral fade of the forest bed; dry VO | 0 | Transgression |
| A09 | 35.0 | **33.8** | Choir whisper | Choir with the verse, hum on Sa | 2 | Devotion answers, as Hanuman rises |
| — | 36.5–39.0 | new | Leap wind | Wind roar (library), then a 1 s hush at 39–40 | 2 | Space before the drums |
| A10 | 40.0 | — | Dhol | Live dhol, taiko-style low drums | 4 | Many ordinary hearts follow dharma |
| A11 | 46.0 | Lightning crack at 46.0, VO from 46.1 | Brass build | Low brass, timpani roll, strings ostinato | 4 rising | Dharma stands up |
| A12 | 50.5 | — | FULL ORCHESTRA | Tutti, choir open vowel, drums, bowstring release on the downbeat | 5 | The climax. The only time |
| A13 | 54.0 | — | Silence | Reverse swell closing into room tone; ash (almost nothing) | 0 | Lets the impact land |
| A14 | 56.0 | — | Tanpura | Tanpura (Sa–Pa) | 1 | The living eye; intimacy |
| — | 60.2 | new | Flame catch | Diya wick catching (foley), placed in the VO pause | 1 | The first diya of the return |
| A15 | 62.0 | **63.0** | Shehnai + choir | Shehnai, choir vowels, strings | 3 | Homecoming, lamps |
| A16 | 68.0 | — | Silence | Room tone only; the light climbs the wall | 0 | Anticipation |
| A17 | 70.0 | — | Title hit + one bell | Single chord and one recorded brass bell; long sustain to 78 | Hit, then 3 | Revelation: अयोध्या |
| A18 | 78.0 | — | Theatre hush | Audience murmur falling to silence, curtain or stage creak, low drone | 1 | "It is live, on stage" |
| A19 | 89.4 | — | Shankh tail | Shankh take (a different take from A02) | 2 | Closes the circle |
| A20 | 90.0 | — | Black | Digital black | — | End |

## 5. Narration: sound review of the three versions

**Script A (A1–A10, GATE1 §7).** This has the best consonant writing of the three. सोन्याहून तेजस्वी…
दगडाहून अढळ has hard retroflex ड and ढ, and "बदलली" lands on a plosive. But its lines are spaced
evenly, about every 5 s, which leaves only one real music window (27–41). Its listed lengths run
1–2 s short (Marathi review). On this cue map it collides three times: A1 runs over the ring-into-water transition; A6 ("अधर्माचा अंधार दाटला", soft
vowel onsets) lands on the dhol entry at 40 and is masked; A9 at 1:06 fills the 68–70 silence.

A8 has a political risk (G1). **Not recommended.**

**Producer's director's cut.** It has the strongest dramatic arc but is the densest, with about 50 s
of narration. 00:02 whispers on top of the shankh (a conch masks a whisper); 00:15 talks into the silence cut;
00:40 sits on the first dhol; 01:07 runs through the 68–70 silence into the title hit, the worst
collision in any version; "उभा राहिला" ends soft (r, h, l) exactly where the release needs an attack.

The arc is right. The timing works against the score.

**F1–F12 (recommended, shots.json).** The best of the three. About 33 s are spoken. It leaves the
music clear at 33–47 (choir only), 50.5–56 and 62–78, so the levels 4, 5, single hit and silence
moments belong to the picture. "ठाकला" gives the release a hard aspirated retroflex attack (ṭh, k),
the best trigger word in any version. "सज्ज व्हा!" is sibilant and cuts through any bed (de-ess
lightly). Five problems remain, all fixable by timing: (1) F3's slot (10.0–16.0) crosses the 15.0
silence cut and starts on the shehnai's first phrase; (2) no breath between lines (F2 → F3 0.1 s,
F6 → F7 none), so 3.5–15 is wall-to-wall voice; (3) F9's slot (47.0–53.0) runs through the 50.5
tutti, where speech is either lost or forces a duck that weakens the hit; (4) F10's slot (56.5–63.8)
overlaps the shehnai and choir entry at 62.0; (5) F8 at 35.0 sits on S12's wind roar (36–40), and F6
at 25.0 starts before its own shot (S09 begins at 25.5), in the chime's decay.

## 6. Proposed timing nudges (for the editor and ECD)

| Line | shots.json | Proposed | Why |
| --- | --- | --- | --- |
| F1 | 3.5 | **3.7** (to about 6.3) | Clear of the shankh's call; the tail is ducked under the whisper |
| F2 | 6.5 | **6.7** (to about 9.7) | "जागी" lands at about 8.4, on the morph; it follows the ring attack |
| F3 | 10.0 | **10.8–14.7** | The shehnai gets 10.0–10.8 alone; the line ends before the cut. Needs the trim below |
| F4 | 16.0 | — (16.0–17.2) | Between the first and second ornament clinks |
| F5 | 21.5 | **21.6** | After the bansuri's first phrase; the flute answers after the word |
| F6 | 25.0 | **25.4** (to about 27.0) | "मर्यादेची" lands at about 26.0, on the arrow tip drawing the line |
| F7 | 27.3 | **27.9** (to about 32.9) | One breath after F6; the diya puff falls at 32.9, after "ओलांडल्या…" |
| F8 | 35.0 | **33.8** (to about 36.8) | On Hanuman rising; the visarga releases into the leap wind |
| F9 | 47.0 | **46.1–50.4** | "ठाक" at about 50.0, "-ला" ends 50.4, tutti at 50.5. The pause after "धर्म…" is held to 0.3 s |
| F10 | 56.5 | **56.3–62.9** | Breath after "लोटली…". The flame catch (60.2) goes in the pause after "तेज…". "मावळले नाही." ends before the shehnai enters at 63.0 (moved from 62.4 by the timeline validator: the line needs about 6.6 s) |
| F11 | 78.3 | **78.8** (to about 81.9) | Let the hush be heard first; "रंगमंचावर" lands on the proscenium reveal |
| F12 | 85.2 | **85.4** (to about 87.9) | Card 2 is up first; 1.5 s of drone before the shankh tail |

**F3 trim (the Marathi reviewer decides):** "एका नगरीची… एका युगाची…" is 11 syllables, about 3.9 s.
The head noun गाथा is spoken about 3 s earlier in F2, so the restatement that SCRIPT_A_REVIEW added
for the director's cut's 7 s gap is no longer needed. The -ची chain then carries straight into
त्यागाची at 16.0.

Fallback if the reviewer keeps "ही गाथा…": start F3 at 10.2 and hold its pauses to 0.4 s. The shehnai
answers inside those pauses. The line must still end by 14.8.

**F10:** if booth timing runs long, use the review's short fallback "युगे लोटली… पण ते तेज मावळले
नाही."

## 7. SFX list and sources

Recorded means a foley or field session. Library means licensed SFX, with the licence on file.
Generated means AI sound effects, used for temp only unless the user approves them for the master
(record the job ID).

| Time | Sound | Source |
| --- | --- | --- |
| 0.0 | Struck bronze plate or gong, long bloom | Recorded |
| 2.5, 89.4 | Shankh (two different takes) | Recorded (a conch player) |
| 6.0 | Metal bowl ring → lapping river water | Recorded bowl + recorded or library water |
| 10.0 | Distant temple bells | Recorded (with the temple's permission) or library |
| 15.0–17.0 | Gold ornaments set on stone, cloth rustle | Recorded foley (real jewellery, a stone slab) |
| 17.0–20.0 | Wind through a vast gate, footsteps on stone | Library wind + recorded footsteps |
| 20.0–24.0 | Forest air, a few birds (Indian species only) | Library |
| 24.0 | Wrong chime: detuned bell, reversed swell | Recorded bell, pitched in the DAW |
| 25.5–27.0 | Arrow tip scraping earth | Recorded foley |
| 32.9 | Diya blown out, smoke hiss | Recorded foley |
| 36.5–39.0 | Leap: wind roar, sea below | Library; generated layer allowed for the temp |
| 40.0–46.0 | Army: many footfalls, rocks dragged, tree trunks, breath; a close hand gripping rock (44.5) | Recorded foley for the close sounds; library crowd movement (**no chanting, no slogans**) |
| 46.0 | Lightning crack; thunder roll | Library |
| 50.5 | Wooden bow creak, string release, fire-arrow whoosh | Recorded (a real bamboo or wooden bow) + library fire |
| 50.5–54.0 | Ten-headed smoke silhouette: low smoke rumble only. No laughter, growls or gore | Generated or library, tonal only |
| 60.2 | Wick catching | Recorded foley |
| 62.0–68.0 | Many small flames, faint, as texture | Recorded foley, layered |
| 70.0 | One brass temple bell | Recorded |
| 78.0 | Audience settling to a hush, stage creak, curtain | Recorded in a theatre with permission, or library |

## 8. VO direction

- **Voice:** one male Marathi baritone, mature and warm, unhurried, like a storyteller in a temple at
  night. A professional human artist for the master (D5); synthetic voices only for temp and
  auditions, labelled TEMP, never released.
- **Mic:** large-diaphragm condenser at 15–20 cm, slightly off-axis, pop filter, dead booth (all
  space is added in the mix). 48 kHz / 24-bit, peaks around -10 dBFS.
- **Pace:** F1–F10 at 2.3–2.8 syllables/s; F1 a near-whisper; F9 builds and saves the hard attack for
  "ठाकला"; F12 full voice, about 3 syllables/s, one breath.
- **Breaths:** after each "…" (0.4–0.6 s) and before "तेव्हा" (F9); never mid-phrase. Record clean
  breaths separately; the mix may keep one audible breath at 54–56.
- **Takes:** each line to time, 10% slower and 10% faster; F9 against a guide click so "ठाक" lands
  at about 50.0; F3 in both the trimmed and the full version.
- **Pronunciation:** follow SCRIPT_A_REVIEW §3: retroflex ळ, schwa deletion, the "ts" sound in
  "गाथेचे", महानाट्य never नाटक. The human Marathi reviewer is present or approves from the files (D10).
- **Choir (F8):** 6–8 low male voices sing the verse with a light visarga. They are not the narrator.
  Record whisper and hum layers separately.

## 9. Mix and delivery

- **Session:** 48 kHz / 24-bit. Convert every source with `sox in.wav -b 24 out.wav rate -v 48k`.
  The picture is 24 fps; all stems are sample-aligned from 0.000 to 90.000 s.
- **Stems** (stereo WAV, same length and start): `score` (orchestra, shehnai, bansuri, tanpura),
  `percussion`, `choir`, `sfx`, `vo`. Also an M&E mix (no VO) for the 30 s and 15 s cuts, and dry VO.
- **Null test:** the five stems summed must match the full mix, residual below -60 dBFS
  (`ffmpeg … amix=inputs=5:normalize=0`, then subtract with `aeval`).
- **Social master:** -14 LUFS integrated (±1 LU), true peak ≤ -1 dBTP. Use a two-pass ffmpeg
  `loudnorm` with `linear=true` (pass 1: `print_format=json`; pass 2: feed the measured values back).
  Do not reach -14 by limiting level 5. If the dynamic range puts the integrated level at -15, raise
  levels 3 and VO first.
- **Archive (broadcast-style) master:** -24 LKFS integrated (±1), true peak ≤ -1 dBTP (-2
  recommended). Made from the **pre-limiter** mix, so the dynamics are kept.
- **Checks:** `ffmpeg -i mix.wav -af ebur128=peak=true -f null -` per master (logs to
  `quality-control/`, QC owner); mono fold-down (VO and shankh intact); phone-speaker preview with a
  200 Hz high-pass (A01, A10, A12 must still read); earbuds.
- **Encodes:** social AAC-LC 320 kbps, 48 kHz in the 9:16 MP4; archive WAV 48/24 plus stems.
- **Documentation:** every ffmpeg and sox command goes in `music/MIX_LOG.md` with date, inputs and
  outputs.

## 10. Rights register (template, one row per audio asset)

Rules: no copyrighted music, temp score included (original, generated under clear commercial
terms, or licensed and logged here); no library cue imitating a known score; the stage production's
own music only once cleared (EVENT_FACTS §6 item 8, `[[MISSING]]`); AI assets record tool, model
version, job ID and terms URL on the generation date; performer releases signed before the session.

| Asset ID | File path | Cue(s) | Type (composed / recorded / library / generated) | Creator or performer | Tool and model version or library and catalogue no. | Licence and terms (URL, date) | Commercial, social and broadcast use? | Territory and term | Attribution required | Proof (contract, invoice, release, screenshot path) | Cleared by and date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MUS-001 | `music/…` | A04 | composed | [[MISSING: composer]] | — | work-for-hire, [[MISSING]] | | | | | |
| SFX-001 | `sound-effects/…` | A02 | recorded | [[MISSING: shankh player]] | — | performer release | | | | | |
| VO-001 | `voiceover/…` | F1–F12 | recorded | [[MISSING: voice artist]] | — | voice agreement (all media, perpetual) | | | | | |

## 11. Open items

- **G7 (music tool) is not decided.** The research file lists ElevenLabs Music at $0.15/min and
  ElevenLabs SFX at $0.12/min, unverified today. A temp score of about 10 × 90 s iterations is about
  $2.25. Quote only; nothing is submitted.
- **Bookings and rights** (producer): composer, shehnai, shankh and dhol players, choir, voice
  artist; rights to the stage production's own music.
- **Timing nudges** (section 6): editor and ECD. **F3 trim:** human Marathi reviewer.
