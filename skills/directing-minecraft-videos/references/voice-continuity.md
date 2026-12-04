# Voice Acting, Dialogue Delivery & Audio Continuity for 3D Minecraft Videos

This reference guide establishes the authoritative voice acting, narration continuity, dialogue delivery, and sound design specifications for 3D Minecraft video directing across **Style M1 (Classic Voxel Adventure)**, **Style M2 (Expressive Character Comedy)**, and **Style M3 (Cyberpunk Action Parable)**.

Voice and audio continuity belongs to the entire video production, not to individual clips. Every clip generated for a given video must adhere to the same frozen voice profile, native Minecraft sound effects catalog, and continuous background music arc.

---

## 1. Core Principles of Minecraft Voice & Audio Direction

1. **Audio-Only Declaration**: Spoken dialogue and voiceover must always be specified as off-screen audio:
   ```text
   Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
   ```
   Video diffusion models must never be asked to render on-screen dialogue balloons, speech bubbles, comic text, or burned-in subtitles into video pixels.
2. **Video-Level Voice Profile Lock**: Select one complete voice profile (or approved multi-character roster) during Phase A, and repeat its exact verbatim text block across all N standalone clip prompts in Phase B. Never abbreviate the profile to "same narrator as clip 1" or a speaker label alone.
3. **Word Budget & Pacing Calibration**: Calibrate spoken dialogue strictly to **18–25 spoken English words per 10-second clip** (~120–150 words per minute). This leaves a mandatory **0.4-second audio buffer** before clip boundaries to prevent abrupt audio cutoffs during video stitching.
4. **Emotional Arc Separation**: Dramatic tension, panic, comedy, and triumph are carried by character animation, camera motion, native SFX, and musical progression—not by altering the narrator's core vocal timbre, pitch register, or recording acoustics.

---

## 2. Minecraft Voice Profile Matrix (4 Production Profiles)

Select from these four standardized voice profiles based on your visual style and narrative genre:

### Profile 1: The Overworld Lore Narrator (Classic Adventure & Parables)
- **Role**: Authoritative, engaging storyteller for survival lore, history, and moral parables (Ideal for Style M1 & M3).
- **Profile DNA**: Adult male (30s–40s), General American accent, warm clean baritone, medium-low pitch, rich chest resonance, zero rasp or breathiness, steady 130 WPM speaking pace, close dry studio recording without room reverberation.
- **Verbatim Production Prompt Block**:
  ```text
  One off-screen adult male narrator throughout. General American accent, warm clean baritone, medium-low pitch, rich chest resonance, no raspiness or breathiness. Steady conversational delivery at 130 words per minute, confident cadence, and close, dry studio sound. Keep identical vocal timbre, register, accent, pace, and recording quality throughout. Emotional progression belongs to the visuals and music; do not alter the narrator's vocal identity or switch speakers.
  ```

### Profile 2: Steve (Canonical Survivalist Hero)
- **Role**: Pragmatic, brave, slightly deadpan Minecraft protagonist facing absurd survival odds (Ideal for Style M1).
- **Profile DNA**: Young adult male (mid-20s), General American accent, grounded tenor-baritone, clear and friendly, practical inflection, 140 WPM, reacts with sharp comedic gasps or calm tactical resolve, close dry studio recording.
- **Verbatim Production Prompt Block**:
  ```text
  One young adult male protagonist voice (Steve). General American accent, grounded tenor-baritone, clear friendly timbre, natural conversational inflection at 140 words per minute. Punctuate dialogue with grounded practical reactions and sharp comedic timing. Dry, close-mic studio recording with zero artificial reverb. Maintain consistent vocal pitch, timbre, and delivery throughout all scenes.
  ```

### Profile 3: Expressive Heroine / Energetic Gamer (Aphmau / JJ Style)
- **Role**: High-energy, animated comedic protagonist for domestic shorts, companion pet banter, and food heists (Ideal for Style M2).
- **Profile DNA**: Young adult female / energetic teen (18–24), General American accent, bright clear soprano-mezzo, forward facial resonance, dynamic pitch contours, lively 145 WPM cadence, rhythmic pauses perfectly timed for kinetic subtitle pop-ins, dry studio treatment.
- **Verbatim Production Prompt Block**:
  ```text
  One high-energy young female protagonist voice. General American accent, bright clear soprano-mezzo timbre, forward facial resonance, no vocal fry. Energetic, expressive comedic delivery at 145 words per minute with dynamic pitch inflections and crisp punchline timing. Close, dry studio sound with zero room echo. Preserve identical vocal identity, brightness, and tempo across all shots.
  ```

### Profile 4: Comedic Mob / Quirky Sidekick (Inner Monologue & Slapstick)
- **Role**: Anxious Creeper, plotting tuxedo cat, nervous Villager, or panicked sidekick (Ideal for Style M1 & M2 comedy).
- **Profile DNA**: Youthful or ageless character, agile animated tenor / quirky tone, breathy comedic excitement, wide pitch dynamics, rapid-fire 150 WPM with sudden comedic pauses right before explosions or catastrophes, dry studio sound.
- **Verbatim Production Prompt Block**:
  ```text
  One animated quirky character voice. Agile expressive tenor, slightly breathy comedic timbre, playful pitch swings, rapid delivery at 150 words per minute punctuated by sudden deadpan pauses. Crisp close-up studio capture with zero background noise. Keep the exact same quirky vocal caricature and recording treatment across all clips.
  ```

---

## 3. Dialogue Delivery & Kinetic Subtitle Synchronization

Short-form video retention relies heavily on synchronized kinetic typography. Direct spoken delivery to maximize caption impact:

1. **Rhythmic 2–4 Word Bursts**: Structure spoken lines so that emphasis falls naturally every 2 to 4 words. This allows post-production kinetic subtitle templates (`Lilita One` / `Montserrat Black`) to execute scale-bounce pop animations (`0.85 -> 1.15 -> 1.0` scale in 0.15s) in sync with speech:
   - *Example*: `"Rule number one... (pop) of the Overworld: (pop) NEVER celebrate... (pop) until the door is shut!"`
2. **Clear Sentence Boundaries**: Use periods and em-dashes to create clean 0.2–0.3s visual pauses between thoughts. Strictly eliminate rambling run-on sentences.
3. **Multi-Speaker Discipline**: When a scene features two speakers (e.g. Steve and Villager, or JJ and Cat), freeze both full voice profiles in Phase A and label each spoken line explicitly:
   - `Steve (VO)`: "Did you touch my diamond pickaxe?"
   - `Villager (VO)`: "Hrmm! (I traded it for emeralds!)"
4. **Silent Video Support**: If the user requests a non-verbal slapstick video, declare `Spoken Dialogue: None (Mime slapstick with native SFX and BGM only)` and omit voiceover instructions from the prompt blocks.

---

## 4. Native Minecraft SFX Design & Audio Library

Every Phase A storyboard and Phase B prompt must incorporate authentic, native Minecraft sound effects to ground the visuals in the game universe:

### Mob Sound Effects
- **Creeper**:
  - Fuse Hiss: Pneumatic rising hiss (`ssssss...`, 2.5s duration) with white texture expansion.
  - Detonation: Concussive low-end explosion thud with falling block debris audio.
- **Tuxedo Cat**:
  - Inquisitive Chirp: Bright high-pitched chirp (`mrrp!`) when noticing food or moving items.
  - Purring: Low rhythmic soothing purr when rubbing against player blocks.
  - Panic Yowl: Sharp startled screech and scampering claw taps when knocked or surprised.
- **Zombie**: Low gutteral groans (`bruuuh...`), heavy wooden door-banging thuds.
- **Skeleton**: Wooden bone clatter, taut bowstring draw creak, sharp arrow release twang.
- **Villager**: Resonant nasal grunts (`"Hrmm"` / `"Huh?"`), high-pitch emerald chime on trade completion.

### Mechanical & Redstone Sound Effects
- **Pistons**: Sharp wooden extension snap (`thwack!`), muffled mechanical retraction thud.
- **Chests & Containers**: Squeaky wooden hinge creak on opening, solid wooden latch click on shut.
- **Doors & Trapdoors**: Deep oak door swing creak, heavy iron door metallic slam.
- **TNT & Traps**: Lever click, pressure plate stone snap, TNT fuse sizzle (`tssss...`), violent blast wave.

### Environmental & Action Sound Effects
- **Footsteps by Voxel Material**: Crisp grass crunch, loose gravel shuffle, solid stone tap, hollow oak wood plank thud.
- **Combat & Tools**: Quick sword swing whoosh, metallic shield block ring, rhythmic pickaxe stone cracking, ceramic/block shattering particle crunch.
- **Liquids**: Resonant water plunge splash, bubbling viscous lava pops.

---

## 5. BGM Score Continuity & Audio Mixing Architecture

### Continuous Musical Score
The background music score must maintain uninterrupted continuity across all edits. Do not restart or jarringly change BGM tracks between 10-second clips:
- **Clip 1**: Establishes the core musical theme, tempo, and key.
- **Clips 2 to N-1**: Sustains tempo and instrumentation, dynamically building tension or comedic cadence.
- **Final Clip**: Resolves the theme with a decisive cadence or comedic punchline stinger.

### Style-Specific BGM Genres
- **Style M1 (Classic Voxel)**: Nostalgic C418-style ambient piano (`Subwoofer Lullaby`, `Wet Hands` aesthetic) transitioning into upbeat acoustic exploration music.
- **Style M2 (Expressive Comedy)**: Playful pizzicato strings, bouncy acoustic guitar strumming, light xylophone accents, and comedic bass-drop stingers.
- **Style M3 (Cyberpunk Action)**: Dark driving synthwave, arpeggiated analog synthesizers, crisp electronic hi-hats, and deep sub-bass pulses.

### Production Audio Mix Hierarchy (dB Standards)
In post-production mixing, balance audio stems according to this decibel hierarchy:
- **Spoken Voiceover / Dialogue**: Prominent and clear at **-3 dB to -6 dB**.
- **Synchronized Native SFX**: Punchy and tactile at **-6 dB to -12 dB** (ducking slightly under speech).
- **Background Music (BGM)**: Ducked to **-18 dB to -24 dB** during voiceover, swelling to **-12 dB** during silent action beats and punchlines.

---

## 6. Audio Continuity Verification Checklist

Before releasing Phase A storyboards or Phase B prompt packages, verify:
- [ ] Every spoken line contains the explicit declaration: `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.`
- [ ] One complete voice profile is frozen in Phase A and copied verbatim into 100% of Phase B prompts.
- [ ] Spoken English dialogue is budgeted strictly to 18–25 words per 10-second clip.
- [ ] A 0.4s audio buffer exists before clip boundaries to prevent stitched audio clipping.
- [ ] Spoken dialogue is phrased in rhythmic 2–4 word bursts for kinetic subtitle synchronization.
- [ ] Native Minecraft sound effects (mob sounds, mechanical clicks, footsteps) are explicitly detailed.
- [ ] Continuous BGM score genre is specified and maintained across all shots.
- [ ] 100% of legacy 2D terms, flat line-art references, and outdated voice IDs are purged.
