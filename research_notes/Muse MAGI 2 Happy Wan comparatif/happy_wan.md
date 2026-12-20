# Happy Wan / Happy Wan Prime (Higgsfield `happy_wan`, `happy_wan_prime`) — profile, as of 20 Dec 2026

> Method note: in this environment WebFetch was blocked for every host tried (higgsfield.ai, fal.ai, datacamp.com, docs.modelstudio.console.alibabacloud.com). Findings come from (a) the **Higgsfield MCP model catalogue** (`models_explore get`), which is a first-party spec source, and (b) **web-search result summaries/snippets** of the cited pages, not full-page reads. Treat numeric claims from third-party pages as "as reported by snippet". The model launched ~7–8 Dec 2026, so evidence is about two weeks old and largely vendor/reseller blogs.

## 1. Identity: who makes it, release date, relation to Wan / Happy Horse, Happy Wan vs Prime

### Takeaway
Happy Wan ("HappyWan") is Alibaba's newest video model, released 7–8 Dec 2026, previously blind-tested under the codename "Black Falcon" and nicknamed "Wan 4.0" by outlets (Alibaba does not officially use "Wan 4.0"). It is a successor to Wan 3.0 and comes from the same Alibaba lab (ATH) that made HappyHorse, but HappyHorse (1.0/1.1) remains a separate model. Prime = faster, more expensive tier with the same features; on Higgsfield Prime also adds 4K and HDR.

### Cited Findings
- Alibaba's newest video model; appeared in blind tests as "Black Falcon"; some outlets call it Wan 4.0; a fal press release gives the official name HappyWan; Segmind notes Alibaba's own pages do not use "Wan 4.0" as of 7 Dec 2026 — [Segmind](https://www.segmind.com/wan-4); [fal press release (PRNewswire)](https://www.prnewswire.com/news-releases/fal-launches-alibabas-happywan-ai-video-model-302959545.html); [Pixlr](https://pixlr.com/happy-wan/)
- Release date: 7 Dec 2026 per several pages; others say 8 Dec 2026 in Model Studio and fal — [DataCamp (snippet)](https://www.datacamp.com/blog/happy-wan); [Yotta Labs](https://www.yottalabs.ai/post/black-falcon-happywan-wan-4-0-specs-pricing). One comparison page calls the Black Falcon link "unconfirmed" — [happywan-jp](https://happywan-jp.com/en/compare/happywan-vs-wan-3-0-prime)
- Official Alibaba Cloud Model Studio documentation exists (a "HappyWan Video Generation Prompt Guide") — confirms Alibaba ownership — [Alibaba Cloud docs](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide)
- Relationship: described as built on Wan and HappyHorse work by the ATH multimodal generation lab; fal calls it the successor to Wan 3; HappyHorse 1.1 remains a separate current model on Model Studio. API model IDs `happywan` and `happywan-prime` ("faster, same features"), `happywan-prime-us` added 8 Dec. HappyWan watermark defaults off (HappyHorse defaults on). — [wan27ai.net (reseller blog, single source)](https://wan27ai.net/blog/happywan-vs-happyhorse)
- HappyHorse background: Alibaba claimed it in April 2026 after it topped Artificial Analysis T2V under an alias; from Alibaba Token Hub (ATH); reportedly built by Taotian Group team led by Zhang Di (ex-Kling lead) — [Bloomberg](https://www.bloomberg.com/news/articles/2026-04-10/stealth-alibaba-video-ai-model-tops-global-ranking-on-debut); [Caixin](https://www.caixinglobal.com/2026-04-10/alibaba-unveils-happyhorse-after-ai-model-tops-video-rankings-under-alias-102432775.html); [Hedra](https://www.hedra.com/models/video/alibaba/happy-horse)
- vs Wan 3.0: max length per request raised from 30 s to 45 s; up to 70 reference inputs; Wan 3.0 keeps a seed setting that HappyWan lacks (vendor page) — [Yotta Labs](https://www.yottalabs.ai/post/black-falcon-happywan-wan-4-0-specs-pricing); [commandlyne](https://commandlyne.ai/resources/blog/happywan-vs-wan-3-0-compared-benchmarks-and-pricing/)
- Higgsfield lists provider as "Falcon" for both `happy_wan` and `happy_wan_prime` (codename carry-over) — Higgsfield MCP `models_explore` (first-party catalogue, queried 20 Dec 2026)
- Prime: same four modes and 2–45 s clips; faster; higher credit cost; Higgsfield changelog says 4K + optional HDR available in Prime (Video → Happy Wan Prime → Quality → 4K) — [Higgsfield prompt guide](https://higgsfield.ai/blog/happy-wan-prompt-guide); [Higgsfield changelog](https://higgsfield.ai/changelog)

### Inferences
- "Happy Wan" ≠ "Happy Horse": same Alibaba lab/family lineage, different product. Happy Wan is the Wan line's next generation (post Wan 3.0), branded with the "Happy" prefix from HappyHorse.
- Choosing Prime is about turnaround time (and 4K/HDR), not quality differences in features; no source claims Prime has better motion/faces.

### Gaps
- No official Alibaba press release text was retrieved; no official statement on architecture, parameter count or open weights for HappyWan (HappyHorse 1.0 was reportedly Apache-2.0; nothing found for HappyWan).
- Whether Prime's output quality differs from standard (beyond speed) is undocumented.

## 2. Official specs and features

### Takeaway
On Higgsfield both models do text-to-video, start/end-frame, multimodal reference video (up to 50 images, 10 videos, 10 audio clips), video edit and video extend, with native audio on by default, 2–45 s, 480p/720p/1080p (+4K/HDR for Prime), and 9:16 supported. Lip-sync and voice-from-audio-reference are covered in Alibaba's prompt guide but not named as a parameter.

### Cited Findings
- Higgsfield catalogue (both): modes `generate`, `video_edit`, `video_extend`; duration 2–45 s whole seconds (editing uses source duration), default 5; resolution 480p/720p/1080p (Prime adds `4k`), default 720p; `generate_audio` default true; Prime has `dynamic_range` sdr/hdr for 4K. Aspect ratios: auto, 21:9, 16:9, 4:3, 1:1, 3:4, **9:16** (Prime also UHD, DCI). Media roles: `start_image` (cannot combine with references), `end_image` (can be alone, not with references), `image_references` max 50, `video_references` max 10 totalling 45 s (edit needs exactly one; extend continues the first and uses the rest as references), `audio_references` max 10, each 2–45 s — Higgsfield MCP `models_explore get happy_wan` / `happy_wan_prime` (20 Dec 2026)
- Up to 70 references total (50 images + 10 videos + 10 audio); 45 s consistent video in one pass with native dialogue, music and sound — [Pixlr](https://pixlr.com/happy-wan/); [XiaoHu.AI](https://xiaohu.ai/en/article/happy-wan/)
- Alibaba's prompt guide has an audio-reference section whose examples ask for lip movements in sync, a voice-trait section, and a singer option separating a background song from an on-screen singer with lip-sync; sound section says dialogue must match lip movements — [Alibaba Cloud prompt guide (via search snippet)](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide)
- Conflict: one third-party guide says no official page claims "lip sync" by name and that the API reference only asks for English or Chinese prompts; advises validating pronunciation and mouth movement in target language — [imagine.art](https://www.imagine.art/insights/what-is-happywan); [budgetpixel](https://budgetpixel.com/learn/how-to-use-happywan)
- Third-party guide lists audio-reference modes "voice timbre cloning" and "verbatim lip-sync"; reference audio MP3/WAV only works when an image or clip is also attached — [apimodels.app](https://apimodels.app/happywan-guide); [oakgen](https://oakgen.ai/blog/how-to-use-happywan) (third-party, unverified)

### Inferences
- Start/end frame mode and reference mode are mutually exclusive: you cannot lock a labelled-bottle first frame *and* give character/voice references in the same call. For a product shot, choose either start-frame (exact first image) or references (more freedom, more drift).
- A French voice can likely be steered via an audio reference (voice timbre), which Muse/MAGI comparisons should test.

### Gaps
- No official list of supported spoken languages for HappyWan was found (one reviewer claims "30+ languages", unverified).
- Max length of extend chains beyond 45 s not documented.

## 3. Reported strengths and weaknesses

### Takeaway
Strengths reported: long single takes (45 s), faithful verbatim delivery of scripted lines (incl. French in one test), multi-character dialogue, hand/object physics, often-correct on-screen text, multi-reference consistency, video editing. Weaknesses: slow renders, unwanted background music added to quiet scenes, drift on long text-only prompts, small detail drift (rings, lids), occasional invented gibberish text near product labels, mechanical voice on voice-replacement edits.

### Cited Findings
- NeuralMinute (Higgsfield, Plus account, 7 Dec 2026, 10 tests/12 clips, 272.75 credits): usable talking UGC clip, a two-voice drama scene and correctly spelled on-screen text on first run; judged a good pick for short clips with spoken lines — [NeuralMinute](https://www.neuralminute.com/reviews/happy-wan/)
- Lines in Spanish, Japanese, **French** and Hindi came out word for word with lips in sync (one independent test) — [promptslove / imagine.art (search summary)](https://promptslove.com/blog/happywan-review/); Swahili and Mexican Spanish lip-synced; Turkish "wobbled in a few spots" — [catclaw](https://www.catclaw.ai/guides/happywan-vs-seedance-2-5-vs-magi-2)
- Talking-head UGC: HappyWan delivered lines word for word with natural tone; Seedance 2.5 added extra words and stray captions — [Atlas Cloud](https://www.atlascloud.ai/blog/tips/happywan-vs-seedance-2-5-review); similar single case (Seedance added "See?") — [Virse](https://www.virse.ai/blog/happywan-review)
- Two-character dialogue: HappyWan narrowly won, cuts within one frame of each timestamp — [Segmind blog](https://blog.segmind.com/seedance-2-5-vs-happywan-both-tested-with-detailed-pricing-and-features-comparison/)
- Hands/objects: best of three in a chef/butter test (butter picked up, put in pan, melts); but small details wander (ring changes finger, lid loses loop) — [Renoise](https://renoise.ai/blog/happywan-review)
- Text: "MAPLE & RYE", "OAT LATTE" spelled correctly on signs; but in a reference-only product test HappyWan invented a line of gibberish under the label and changed the can's shape — [promptslove](https://promptslove.com/blog/happywan-review/); [imagine.art](https://www.imagine.art/insights/what-is-happywan)
- Voice replacement edit: face swapped well but new voice sounded mechanical; MAGI-2 did the same job with natural voice and matching lips — [Renoise](https://renoise.ai/blog/happywan-review)
- Adds generic background music to quiet dialogue/ambient shots (Renoise, 54 runs; MattVidPro on launch day); fix: write "No music" or name the music — [Renderforest / fxroom summaries](https://www.renderforest.com/blog/happywan); [fxroom](https://fxroom.ai/blog/happywan-prompts-structure-reference-workflow-guide)
- Long text-only takes drift; a 20 s test skipped one scripted checkpoint — [Renoise](https://renoise.ai/blog/happywan-review)
- Vertical short-video test: Seedance stayed truer to character settings; HappyWan looked more like real smartphone selfies (good for UGC realism) — [Longbridge news on Segmind test](https://longbridge.com/en/news/308064540)
- Music video: one comparison says HappyWan won on multilingual music videos, beat cuts, stylized VFX and one-takes; audio beat sync scored 81% (single vendor-style source) — [Atlas Cloud](https://www.atlascloud.ai/blog/tips/happywan-vs-seedance-2-5-review); [beatviz](https://beatviz.ai/blog/happywan-ai-video-generator-music-video)

### Inferences
- Realistic UGC talking people and dialogue dramas are HappyWan's best-evidenced strengths; its "smartphone selfie" texture favours UGC realism.
- Labelled bottle: use start-frame mode with the exact packshot rather than references, and still check every frame for invented text.
- Always state the sound bed explicitly ("no music", or the music you want) — critical for voice-over ads where music is added in post.

### Gaps
- No published test of stylized 3D/Pixar-like or cartoon characters speaking or singing French; no anime/Pixar singing-specific test found.
- No Reddit/X primary posts surfaced in search; "user feedback" is all via blogs.

## 4. Benchmarks and comparisons (Muse Video 2, MAGI-2, Seedance, Kling, Veo)

### Takeaway
On Artificial Analysis (mid/late Dec 2026) HappyWan is effectively tied at the top of image-to-video (~1186, with PixVerse V7 1186 and Muse Video 2 720p 1185; MAGI-2 1156), #3 on text-to-video (~1197, behind PixVerse V7 1209), and ~#2 on video editing (1245). "Tops all six leaderboards" press claims are contradicted. Arena (LMArena-style) puts Muse Video 2 #1 text-to-video. Head-to-head with MAGI-2 is close; blind votes slightly favour MAGI-2 overall, tie on talking/lip-sync.

### Cited Findings
- AA I2V v2.1: HappyWan 1186, Seedance 2.5 1158, Kling 4.0 1137; SandBase (19 Dec 2026) shows HappyWan and PixVerse V7 tied 1186, Muse Video 2 1185 — [Artificial Analysis I2V](https://artificialanalysis.ai/video/leaderboard/image-to-video); [SandBase](https://sandbase.ai/blog/december-2026-video-model-leaderboard-2026)
- AA T2V v2.1: PixVerse V7 1209, HappyWan 1197±14 (#3 as of 18 Dec), Seedance 2.5 1151, Kling 4.0 1143, Veo 3.1 962 — [Artificial Analysis T2V](https://artificialanalysis.ai/video/leaderboard/text-to-video)
- AA Video Editing v1.2: HappyWan 1245±14 (#2), Seedance 2.5 1168 — [Artificial Analysis Editing](https://artificialanalysis.ai/video/leaderboard/video-editing)
- "Tops all six leaderboards" claim — [Coinotag](https://en.coinotag.com/alibaba-happywan-tops-ai-video-leaderboards) — contradicted by board data above
- HappyWan I2V 1186, Muse Video 2 (720p) 1185, MAGI-2 1156; Arena video board has Muse Video 2 #1 T2V with 1,595 — [imagine.art Meta Muse comparison](https://www.imagine.art/insights/meta-muse-vs-ai-models-2026); [eachlabs](https://www.eachlabs.ai/blog/happywan-vs-magi-2)
- Specs vs rivals: Muse Video 2 4–30 s, 720p cap; HappyWan 2–45 s, 1080p (4K on Prime/Higgsfield); MAGI-2 up to 30 s, 1080p (upscaled) — [SandBase price table](https://www.sandbase.ai/blog/new-video-models-price-clip-length-december-2026/)
- Renoise blind votes: overall MAGI-2 54.2% vs HappyWan 45.8%; talking/lip-sync HappyWan 69.0%, MAGI-2 68.0%, Seedance 2.5 54.0% — [Renoise on dev.to](https://dev.to/renoiseai/same-prompt-is-not-a-benchmark-what-blind-votes-say-about-happywan-vs-magi-2-vs-seedance-25-5f64)
- Vendor guidance: Muse Video 2 for scripted dialogue and text fixes, HappyWan for long or multi-reference work, MAGI-2 for 1080p dialogue clips (marketing-adjacent, one source admits no test clips generated) — [eachlabs](https://www.eachlabs.ai/blog/happywan-vs-magi-2); Nereo recommends MAGI-2 for dialogue-heavy scenes and lip sync — [Nereo](https://www.nereo.io/blog/happywan-vs-seedance-2-5-vs-magi-2)
- Black Falcon reportedly #1 on Higgsfield Arena (~1173–1198 Elo vs Wan 3.0 ~935; community snapshots) — [blackfalconai.app (fan/tracker site)](https://blackfalconai.app/)

### Inferences
- On blind quality, HappyWan, Muse Video 2 and MAGI-2 are within noise of each other; the decision should hinge on features: HappyWan's 45 s single take, audio references (voice timbre), 70 references, editing, 1080p/4K; Muse's 720p cap is a real limit for 1080×1920 delivery (needs upscale).
- For dialogue/lip-sync it's a coin flip between HappyWan and MAGI-2 → same-script A/B test in French recommended.

### Gaps
- No French-language head-to-head of HappyWan vs Muse Video 2 vs MAGI-2 found; no stylized-character comparison of the three.

## 5. Prompting best practices, pricing, speed

### Takeaway
Prompt as a timed shot list, put dialogue in quotes with named speaker and language, add "lip sync", state music/no music, map numbered references carefully. Higgsfield pricing has changed since launch (sources conflict); roughly 10 credits/5 s at 720p (std) vs 15–23.75 (Prime). API ~US$0.20/s at 1080p. Standard renders are slow (15 s clip ≈ 9–12 min; 45 s ≈ 43 min); Prime is faster but no measured times found.

### Cited Findings
- Write the line in its language inside quotation marks, name the speaker, add "Lip sync", then have a native speaker check accent — [budgetpixel](https://budgetpixel.com/learn/how-to-use-happywan)
- Use shot-list structure over one-line descriptions; number each reference list separately and keep a written map, as reordering changes which file a number points to — [fxroom](https://fxroom.ai/blog/happywan-prompts-structure-reference-workflow-guide); [apimodels.app](https://apimodels.app/happywan-guide)
- Write "No music" or name the music to prevent unwanted scores; split long generations into timed blocks — [fxroom](https://fxroom.ai/blog/happywan-prompts-structure-reference-workflow-guide)
- Higgsfield credits (conflicting, prices changed): launch rate 3.5 cr/s at 720p and 6.75 cr/s at 1080p (NeuralMinute, 7 Dec); Higgsfield guide: Happy Wan 1.75–6.75 cr/s, Prime 2.25–9.25 cr/s; Prime 5 s = 23.75 cr (720p), 46.25 (1080p); third-party check on 10–17 Dec: Happy Wan 10 cr/5 s (720p), 20 (1080p); Prime 15 (720p), 32.5 (1080p) — [NeuralMinute](https://www.neuralminute.com/reviews/happy-wan/); [Higgsfield prompt guide](https://higgsfield.ai/blog/happy-wan-prompt-guide); [toolcolumn](https://www.toolcolumn.com/learn/higgsfield-happy-wan-credits-and-pricing); [Aliteq](https://aliteq.com/how-much-does-happy-wan-cost)
- API: HappyWan ~$0.20/s at 1080p vs HappyHorse 1.1 $0.18/s — [wan27ai.net](https://wan27ai.net/blog/happywan-vs-happyhorse); 30 s clip: Muse Video 2 720p $0.40(?), MAGI-2 1080p $0.40, HappyWan 1080p $1.00 per SandBase table (as snippeted; figures look inconsistent with $0.08/s ×30 s = $2.40, treat with caution) — [SandBase](https://www.sandbase.ai/blog/new-video-models-price-clip-length-december-2026/)
- Speed: 15 s clips took 9–12 min each, 45 s took 43 min (standard); Prime ~40% more expensive — [search summary of review sites (renderforest/catclaw)](https://www.catclaw.ai/guides/happywan-vs-seedance-2-5-vs-magi-2); Seedance finished first in all Segmind test groups — [Longbridge](https://longbridge.com/en/news/308064540). Only measured Prime timing is for Wan 3.0 Prime (30 s: ~5m39 vs ~14m19 standard) — [happywan-jp](https://happywan-jp.com/en/compare/happywan-vs-wan-3-0-prime)

### Inferences
- For iteration-heavy ad work, use standard Happy Wan at 480p/720p for drafts and Prime only for finals or deadline crunch; check the live Generate button for cost.

### Gaps
- Exact current Higgsfield credit prices could not be read (higgsfield.ai not reachable); MCP `estimate_video_cost` could provide them.
- No measured HappyWan Prime render time.

## Fit for the six ad types (synthesis for the report writer; inferences unless cited above)
- **Realistic UGC talking people (FR):** strong candidate — verbatim lines, French tested OK once, selfie-like realism; A/B vs MAGI-2 (tie on blind lip-sync votes). Add "No music".
- **Dialogue dramas:** strong — two-voice scenes, frame-accurate cuts, 45 s single take keeps characters consistent; audio references can fix each voice's timbre.
- **Voice-over + visuals:** good, but must suppress auto-music; can also run with `generate_audio` off and add VO in post.
- **Songs/music videos:** promising (singer option in official guide, beat-sync claims, audio reference up to 45 s) but evidence is single-source; test French singing lip-sync.
- **Stylized 3D/cartoon characters:** no specific evidence; references (up to 50 images) help consistency; untested for French speech on cartoon faces.
- **Product shot with labelled bottle:** risky in reference mode (invented gibberish text, shape change reported); use start-frame mode with the real packshot and verify label frame by frame; 4K/HDR Prime available for hero shots.
