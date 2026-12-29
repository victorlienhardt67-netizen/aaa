# Meta Muse Video 2 (Higgsfield `muse_video_2_0`): strengths, weaknesses, best use cases for short 9:16 French ads

Research date: 20 Dec 2026. **Method caveat:** WebFetch failed for every host tried (dev.meta.ai, research.meta.ai, about.fb.com, imagine.art, buildfastwithai, higgsfield.ai, fal.ai, help.apiyi.com): all returned "ENOTFOUND", which means they are outside this session's network allowlist. Everything below therefore comes from **search-engine result snippets/summaries**, not from reading full pages. Facts attributed to Meta are second-hand unless the snippet clearly quotes Meta's docs. Most sources are launch-week (16–19 Dec 2026) vendor, reseller or aggregator pages.

## 1. Official specs and features

### Takeaway
Meta released Muse Video 2 on 16 Dec 2026. It makes 4–30 s clips at 720p/24 fps with native synchronized audio. It works from text, image, video or audio inputs, offers multi-shot generation plus edit and extend modes, and accepts up to 20 images, 5 videos and 5 audio references, called as @Image1 / @Video1 / @Audio1. 720p is the hard ceiling; there is no 1080p or 4K output.

### Cited Findings
- Meta (AI at Meta on X) announced Muse Video 2 and Muse Image 2 together, citing "multi-shot generation, seamless video extension, and natural-language video-to-video editing with synchronized native audio" — [AI at Meta on X](https://x.com/AIatMeta/status/2133323393197887676); [Meta newsroom](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/) (could not be fetched)
- Clips run 4–30 s at 720p and 24 fps, in six aspect ratios. Access is through the Muse app and the Meta Model API (model ID `muse-video-2.0`); some sources also list Muse Code — search summary of [imagine.art overview](https://www.imagine.art/insights/muse-video-2-overview), [pollo.ai review](https://pollo.ai/hub/muse-video-2-review)
- Inputs, per Artificial Analysis: "generates 4 to 30 second videos at 720p with native audio from text, image, video, or audio" — [Artificial Analysis on X](https://x.com/ArtificialAnlys/status/2133359406905761985)
- Reference limits: up to 20 reference images, 5 reference videos and 5 audio clips per request. Each video must be at least 4 s, with a 30 s combined maximum — [HeyGen model page](https://www.heygen.com/models/muse-video-2); [agentpedia guide](https://agentpedia.codes/blog/meta-muse-video-2-image-2-guide)
- Reference syntax (Meta Model API docs, via search snippet): name each reference @Image1, @Image2… in upload order and say what each one is for. Tags are case-sensitive, and a tag pointing to a missing image returns an error — [dev.meta.ai/docs/muse-video](https://dev.meta.ai/docs/muse-video)
- Voice matching: attach a voice clip as @Audio1 and say in the prompt who speaks with it. Meta reportedly suggests **10–12 s of a single speaker**. The voice "can still change a little from one clip to the next". Meta advises letting the audio reference carry the voice and leaving out voice adjectives. Without scripted words, the model may repeat the words from the sample — [agentpedia](https://agentpedia.codes/blog/meta-muse-video-2-image-2-guide); [nereo how-to](https://www.nereo.io/blog/how-to-use-muse-video-2)
- Edit mode takes one clip as a reference video plus **one** described change (outfit, style, added object, camera move). Edits generate new audio by default; to keep the original, end the prompt with "Keep @Video1's original audio unchanged". Extend continues from the clip's end: you describe only what happens next — [agentpedia](https://agentpedia.codes/blog/meta-muse-video-2-image-2-guide), [flashloop glossary](https://www.flashloop.ai/learn/glossary/what-is-muse-video-2). Sources disagree on whether Edit also accepts extra reference images.
- **Image-to-video / first frame:** supported. Runway's guide says to use image-to-video "when a face, product or first frame has to look exactly right" and gives the example "Muse Video 2, image to video, 8 seconds, 1:1, product photo" — [Runway article](https://runway.com/articles/how-to-use-meta-muse-2). HeyGen suggests using the photo as the opening frame and adding a product sheet so the label stays correct — [HeyGen](https://www.heygen.com/models/muse-video-2). Sources disagree on how strictly the frame is pinned: fal says to write "Start the video exactly on @Image1" ([fal](https://fal.ai/learn/devs/muse-image-2-and-muse-video-2)), while Mage says the image acts as "a strong reference rather than an exact first frame" ([mage.space guide](https://www.mage.space/models/muse-video-2-0/prompting-guide)).
- Release-date discrepancy: HeyGen says 16 Dec 2026; Masonry's availability started 18 Dec — [Masonry](https://masonry.so/blog/introducing-muse-video-2)

### Inferences
- 9:16 is very likely among the six aspect ratios, but I could not see the official list. Confirm it in Higgsfield's model params before relying on it.
- A complete 30 s ad (hook, body, CTA) fits in one generation. Multi-shot hard cuts let a single generation contain several shots.

### Gaps
- I could not read Meta's official docs or blog directly, so the exact aspect-ratio list, the full parameter set and the official language list are unverified.
- No official statement on whether the end frame can be pinned (last-frame control).

## 2. What it is best at / weak at

### Takeaway
Its clearest strengths are realistic acting, dialogue with lip-sync, native audio, multi-shot coherence, extend/edit, and holding a stylized look such as 2D illustration across shots. Its known weaknesses are fast motion (melting or smearing), hands during complex actions, occasional audio-video drift, mirrored or backwards on-screen text in some product shots, and the 720p ceiling.

### Cited Findings
- Artificial Analysis reportedly ranks it first across all 10 evaluated capability categories, including physics, dialogue, lip sync and live-action film — search summary citing [mindstudio](https://www.mindstudio.ai/blog/meta-muse-video-2-release) / [Artificial Analysis on X](https://x.com/ArtificialAnlys/status/2133359406905761985)
- Runway: strong at "realistic performances and dialogue in clips up to 30 seconds" — [Runway](https://runway.com/articles/how-to-use-meta-muse-2)
- A self-described benchmark repo from an API reseller calls it "the undisputed king of hyper-realistic English UGC". The source is biased — [GitHub apimodels/muse-video-2-prompts](https://github.com/apimodels/muse-video-2-prompts)
- Viral realism: TechRadar covered clips called "indistinguishable from reality", including one that simulates 8 micro-expressions — [TechRadar](https://www.techradar.com/ai-platforms-assistants/meta-muse-video-2-goes-viral-with-clips-that-are-indistinguishable-from-reality-including-one-that-simulates-8-human-micro-expressions)
- Lip-sync is "very good", with small eye movements timed to speech. But one reviewer found the delivery "flatter and more generic", and the audio "a bit tinny" — [mindstudio](https://www.mindstudio.ai/blog/meta-muse-video-2-release); [bitesizeai](https://www.bitesizeai.com/muse-video-2-review/)
- Weaknesses Meta reportedly acknowledges: audio-video sync and fast-motion physics. Fast, high-action scenes show object deformation, mushy hand detail and inconsistent physics — [mindstudio](https://www.mindstudio.ai/blog/meta-muse-video-2-release), [smartscope](https://smartscope.blog/en/blog/muse-video-generation-audio-10-second-examples-known-2026/)
- Filmmaker Henry Daubrez praised its prompt adherence; his "one pet peeve" was "melting artifacts on fast movements". Creator Alex (TCTR) found lip-sync very good, but guitar hands that don't follow the track and a picture running about 6 frames ahead of the sound — search summary of [mindstudio film breakdown](https://mindstudio.ai/blog/meta-muse-video-2-film-breakdown) / [HN thread](https://news.ycombinator.com/item?id=50960160)
- Typical artifacts remain: objects inconsistent between shots, glitching background characters, occasional uncanny characters — [mindstudio film breakdown](https://mindstudio.ai/blog/meta-muse-video-2-film-breakdown)
- Stylized animation: one comparison credits it with holding 2D hand-painted or illustrated styles across sequential shots without drifting into generic 3D CGI. A viral "Disney-style fable" demo also circulated — [orcarouter](https://www.orcarouter.ai/blog/muse-video-2-viral-fable-demo); search summary
- Product/text: in Masonry's test, "two of our four selfie product takes came back mirrored, with 'OAT LATTE' printed backwards" — [Masonry](https://masonry.so/blog/introducing-muse-video-2). I found no independent text-rendering benchmark.
- Dialogue caveat: lines without a named speaker "can go to the wrong person". Check each join when extending clips that carry dialogue or music — search summary ([mindstudio](https://www.mindstudio.ai/blog/meta-muse-video-2-release) / [nereo](https://www.nereo.io/blog/what-is-muse-video-2))
- Poor fit for anything that needs 1080p or 4K, or exact lip-sync to **your own** pre-recorded audio — search summary ([mindstudio](https://www.mindstudio.ai/blog/meta-muse-video-2-release))
- Look: in one hands-on test, Muse "feels a little darker and more like film", while HappyWan is "brighter and easier to read" — search summary ([jzcreates](https://jzcreates.com/blog/muse-video-2-examples/) / [happywanvid](https://happywanvid.com/models/muse-video-2))
- Kompozy rates it 3.9/5 — [kompozy](https://kompozy.io/reviews/meta-muse-video-2)

### Inferences
- Best fit for ads: **realistic talking-person UGC or testimonials, and mini-dramas with dialogue and several shots** of up to 30 s, where native audio and multi-shot save pipeline steps. Also good for stylized, illustrated storytelling that has to hold a consistent style.
- Weaker fit: action-heavy or fast-motion shots; close-ups of hands manipulating a product; packshots where the label text must be exact (fix those in post or with a first-frame image and careful QA); and final masters that need 1080p, unless you upscale.
- Lip-syncing to an externally produced French master (for example from ElevenLabs) is reported as a poor fit. Use the @Audio voice reference instead, but expect some drift.

### Gaps
- Almost no systematic, independent testing yet; most claims are launch-week demos or vendor pages.
- Reddit-specific feedback is thin.

## 3. Non-English speech (French) and voice-reference matching

### Takeaway
**I found no evidence, positive or negative, about French speech quality in Muse Video 2.** Reported testing of other languages is mixed: German and Spanish worked with lip-sync, while Swedish showed stress and pronunciation errors. Earlier reports describe unnatural Japanese. Positive dialogue claims are mostly about English. French needs to be tested in-house before committing.

### Cited Findings
- One review says the same headshot plus voice sample produced lip-synced dialogue in English, Spanish and German from a single short script. French was not tested — search summary ([HeyGen](https://www.heygen.com/models/muse-video-2) / [mindstudio MCP article](https://www.mindstudio.ai/blog/meta-muse-video-2-claude-mcp))
- One reviewer said English dialogue, including accents, worked well, but Swedish had "some stress and pronunciation mistakes" — search summary ([bitesizeai](https://www.bitesizeai.com/muse-video-2-review/))
- Earlier user reports mention lip-sync mismatches and unnatural Japanese pronunciation; that source may predate the current release — [smartscope](https://smartscope.blog/en/blog/muse-video-generation-audio-10-second-examples-known-2026/)
- A third-party comparison table leaves Muse Video 2's multilingual lip-sync row blank, where other models list language counts. This is weak evidence from a marketing page — search summary ([musevideo2.tv](https://musevideo2.tv/))
- Voice reference: use 10–12 s of a single speaker. The voice can drift slightly between clips. Don't add voice adjectives, and script the words explicitly — [agentpedia](https://agentpedia.codes/blog/meta-muse-video-2-image-2-guide)

### Inferences
- Since English is where the positive evidence sits ("English UGC") and smaller European languages showed prosody errors, expect French speech to be usable but at risk on stress, liaison and accent. Supplying a native French @Audio voice sample is probably the best lever.
- Because the voice drifts between clips, a multi-clip French ad that needs one consistent voice may need audio replaced in post or a single-generation (≤30 s) workflow.

### Gaps
- No French test, official language list or French-specific user feedback found.
- No data on whether an @Audio reference in one language carries over to a script in another language.

## 4. Benchmarks / leaderboards / head-to-heads

### Takeaway
At launch it led most leaderboards. On Artificial Analysis it is #1 on 5 of 6 video boards, more than 50 Elo ahead on text-to-video with audio. On **image-to-video with audio it is statistically tied with HappyWan**: 1185 vs 1186, within confidence intervals. MAGI-2 sits lower on the boards.

### Cited Findings
- Artificial Analysis: "#1 on five of the six Artificial Analysis video leaderboards, surpassing the next-best model in Text to Video with audio by over 50 Elo points" — [Artificial Analysis on X](https://x.com/ArtificialAnlys/status/2133359406905761985)
- AA text-to-video with audio: Muse Video 2 (720p) 1260, PixVerse V7 1209 (±13), HappyWan 1197 — [sandbase Dec 2026 leaderboard](https://www.sandbase.ai/blog/december-2026-video-model-leaderboard-2026/); [cined](https://www.cined.com/meta-muse-video-2-multi-shot-ai-video-with-sound-tops-text-to-video-rankings/)
- AA image-to-video with audio (I2V v2.1): HappyWan 1186 (±16), Muse Video 2 1185 (±13); some sources also put PixVerse V7 at 1186. AA I2V silent: Muse 1184, HappyWan 1183 — [AA I2V leaderboard](https://artificialanalysis.ai/video/leaderboard/image-to-video) (via search snippet)
- MAGI-2 is reportedly at Elo 1155 on AA I2V; on the T2V-with-audio board, Muse is #1, HappyWan #3 and MAGI-2 #11 — search summary ([imagine.art comparison](https://www.imagine.art/insights/meta-muse-vs-ai-models-2026), [mage.space compare](https://www.mage.space/models/compare/muse-video-2-0-vs-happywan))
- Arena (LMArena-style): text-to-video score 1595 as of 16 Dec, 56 points ahead of Gemini Omni 1.2 Flash. A conflicting report says Arena's *overall* video board has Muse at #2 (1125) behind Happy Wan (1157) — [cined](https://www.cined.com/meta-muse-video-2-multi-shot-ai-video-with-sound-tops-text-to-video-rankings/), [emergent](https://emergent.sh/news/meta-muse-video-2-tops-ai-video-leaderboards) (conflict not resolved)
- Higgsfield Arena: Elo about 1134–1147 depending on the snapshot (one 17 Dec check: 1147 ±26, 70.9% win rate, 3,472 votes) — [agihunt](https://agihunt.info/en/e/1a28158559fa71152cb4be93e3f)
- Head-to-head positioning, from vendor blogs:
  - **vs HappyWan:** Muse for 720p dialogue scenes up to 30 s. HappyWan for 1080p, longer single takes (2–45 s) and many references (up to 70 vs Muse's 20 images + 5 videos + 5 audio clips) — [apiyi Muse vs HappyWan](https://help.apiyi.com/en/muse-video-2-happywan-key-differences-3-scenarios-en.html), [openrouter compare](https://openrouter.ai/compare/alibaba/happywan/meta/muse-video-2), [arcads](https://www.arcads.ai/blog/how-to-use-happywan) (Arcads promotes HappyWan for UGC with the product in hand)
  - **vs MAGI-2:** MAGI-2 outputs 1080p at 25 fps, up to 30 s. "When reference allocation and timelines are the priority, start validating with MAGI-2; when auto-stitching, keyframe modification, and continuation/extension are the priority, start with Muse Video 2" — [apiyi Muse vs MAGI-2](https://help.apiyi.com/en/muse-video-2-vs-magi-2-differences-scenes-en.html)
- Higgsfield published a test against Seedance 2.5 — [Higgsfield guide](https://higgsfield.ai/guides/muse-video-2) (content not readable)

### Inferences
- For text-to-video with dialogue and sound, Muse is the benchmark leader. For image-to-video, the usual ad workflow (approved first frame), Muse and HappyWan are interchangeable on quality, so resolution, length, reference count, price and French quality should decide.
- Elo figures move daily; quote them with their date.

### Gaps
- No benchmark is language-specific (French) or ad-specific.
- Could not open the live leaderboards to verify current numbers.

## 5. Prompting best practices

### Takeaway
Write shot by shot with time ranges and "Hard cut to"; give each @reference one role; put dialogue in quotes with a named speaker; use one camera move per shot; for edits, describe one change only.

### Cited Findings
- Write the scene shot by shot, give each shot a time range, and use "Hard cut to" between shots — [fal](https://fal.ai/learn/devs/muse-image-2-and-muse-video-2)
- One camera move per shot; use a hard cut only for a new scene — [nereo prompts](https://www.nereo.io/blog/muse-video-2-prompts)
- Put spoken lines in quotes, name the speaker, describe sound effects. Repeat distinctive details (clothing, props) across shots and check each shot for drift — [VisionStory](https://www.visionstory.ai/models/muse-video)
- Give each reference one job (character, product, place, first frame). Three or four good angles per character beat many similar ones. Describe what a reference *does* rather than re-describing how it looks — [dev.to](https://dev.to/ref_vid/meta-muse-video-2-takes-20-reference-photos-twice-kling-40-they-only-help-if-each-one-has-a-job-29in)
- For a first frame, write "Start the video exactly on @Image1" — [fal](https://fal.ai/learn/devs/muse-image-2-and-muse-video-2)
- Voice: let @Audio1 carry the voice, skip voice adjectives, and always script the words — [agentpedia](https://agentpedia.codes/blog/meta-muse-video-2-image-2-guide)
- Meta publishes an official prompting skill file — [dev.meta.ai/docs/skills/muse-video-2-guide.md](https://dev.meta.ai/docs/skills/muse-video-2-guide.md) (could not be fetched)
- Edit: one change per pass. To keep the original sound, add "Keep @Video1's original audio unchanged" — [agentpedia](https://agentpedia.codes/blog/meta-muse-video-2-image-2-guide)

### Inferences
- For French ads: write the French dialogue verbatim in quotes with the speaker named, state the language explicitly ("speaks in French"), and attach a French native voice sample as @Audio1. Checking for mirrored text on packaging is a required QA step.

### Gaps
- Could not read Meta's official prompting guide; no guidance found on specifying the spoken language.

## 6. Pricing per second

### Takeaway
Meta's list price is $0.08/s of 720p output, and **input video is also billed at $0.08/s**, so edit and extend cost more. Launch promotions (fal −50%, Higgsfield 1 credit/s until 22 Dec) bring the effective price to about $0.04/s.

### Cited Findings
- Meta API / OpenRouter: $0.08/s video output (720p) and $0.08/s video input; a 30 s clip costs $2.40 — [OpenRouter](https://openrouter.ai/meta/muse-video-2); [emergent](https://emergent.sh/news/meta-muse-video-2-tops-ai-video-leaderboards)
- fal: $0.08/s list, with 50% off until 1 Jan, so about $0.04/s (sources conflict on which figure is current) — [litellm](https://models.litellm.ai/models/muse-video-2), search summary
- Higgsfield: standard 2.75 credits/s (13.75 credits for 5 s); launch promo of 1 credit/s until 22 Dec 2026 (one source says no end date was given). The dollar value depends on the plan: about $0.135/s on Plus monthly vs about $0.035/s on Ultra yearly, checked 18 Dec — [dealcredo](https://dealcredo.com/updates/2026-12-17-muse-video-2-on-higgsfield-0-04-a-second-with-a-64-launch-di/), [aliteq](https://aliteq.com/how-much-does-a-higgsfield-video-cost), [Higgsfield blog](https://higgsfield.ai/blog/muse-2-0-on-higgsfield)
- WaveSpeed: $0.088/s — search summary
- Some resellers claim $0.01/s (BeatAPI). Unverified and probably promotional — [beatapi](https://beatapi.io/blog/what-is-muse-video-2)
- Comparison prices (one source): HappyWan 720p $0.0706/s, PixVerse V7 $0.0675/s. Another source lists HappyWan on Alibaba at $0.14/s output and $0.084/s input video — search summary ([imagine.art comparison](https://www.imagine.art/insights/meta-muse-vs-ai-models-2026))
- Buyer caveats: limited resolution, review effort, and the extra charge for input video — [buildfastwithai](https://www.buildfastwithai.com/blogs/muse-video-2-review)
- Data-governance caveat: one article advises keeping brand footage out of the API for now, citing no zero-data-retention option — [beri.net](https://www.beri.net/article/meta-muse-video-2-muse-image-2-api-0-08-per-second-0-01-per-image-720p-30-seconds-no-zdr-video-creative-ops-pilot-checklist)

### Inferences
- On Higgsfield, Muse is cheap during the promo (1 credit/s vs 2.75 standard). After 22 Dec, compare credit cost against Happy Wan and MAGI-2 using `estimate_video_cost`.

### Gaps
- No verified French-market or EUR pricing; exact Higgsfield credit costs for HappyWan and MAGI-2 not covered here.
