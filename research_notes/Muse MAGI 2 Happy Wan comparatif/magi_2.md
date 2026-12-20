# MAGI-2 (Sand AI / Sand.ai) — profile for 9:16 French-language ads (as of 20 Dec 2026)

Method note: WebFetch could not reach higgsfield.ai, fal.ai or imagera.ai from this environment, so most of what follows comes from search-engine summaries of the pages cited, not full reads. Most MAGI-2 pages are vendor, reseller or SEO sites. Sand.ai's own launch post was not reached directly. Its "known limitations" list is known only through secondary sources that relay it. Treat specific numbers as indicative.

## 1. Identity, maker, release, architecture, official specs

### Takeaway
MAGI-2 is Sand AI's flagship audio+video model, released on 24 Nov 2026. It is a single mixture-of-experts transformer, reported at 480B total and about 28B active parameters, that generates picture and sound together. It makes up to 30 s at 1080p/25 fps with dialogue and lip sync, SFX and music, takes references (images, video, audio), supports first/last frames, and lets you set timed shot cuts in the prompt. Unlike MAGI-1, it is not chunk-wise autoregressive. Do not confuse it with the 114B open-weights "MAGI-2 Preview" from Aug 2026.

### Cited Findings
- Two releases share the name. **MAGI-2 Preview** (Aug 2026) has about 114B parameters, makes fixed 10 s clips in T2V/I2V, and has open weights (Apache 2.0) on GitHub and Hugging Face. **MAGI-2 flagship** came out on 24 Nov 2026: up to 30 s, 1080p, 25 fps, native audio, up to 20 references, first/last frame, timed shot cuts — [ai.miraheze summary via search](https://ai.miraheze.org/wiki/MAGI-2); [HF MAGI-2-preview](https://huggingface.co/sand-ai/MAGI-2-preview); [GitHub MAGI-2-preview](https://github.com/SandAI-org/MAGI-2-preview)
- Scale grew from the Preview (~114B total, ~6B active) to 480B total and ~28B active, trained on ~4T tokens — [Apiyi: MAGI-2 vs Preview](https://help.apiyi.com/en/magi-2-vs-magi-2-preview-114b-to-480b-en.html); [llm-stats](https://llm-stats.com/blog/research/magi-2-launch)
- Conflicts: Higgsfield's launch announcement reportedly says 400B, while most sources and Sand.ai say 480B. One report dates the launch to 25 Nov instead of 24 Nov — [maverickframe](https://maverickframe.com/blog/sand-ai-magi-latest-version/); [note.com techno_news](https://note.com/techno_news/n/n76aa3076a9dd?hl=en)
- Architecture: one transformer processes text, video and audio as a single shared stream (MoE). Unlike MAGI-1, which was chunk-by-chunk autoregressive ([MAGI-1 paper](https://arxiv.org/pdf/2505.13211)), MAGI-2 reportedly builds the clip as a whole — [Clipia review](https://clipia.ai/en/blog/magi-2-review-video-model-test)
- The flagship is hosted only, with no flagship technical report yet. Sand.ai says it will open-source the model and publish a report but gives no date. Some sources disagree about whether a report exists — [scenemixer: paper](https://scenemixer.com/guides/magi-2-paper/); [maverickframe](https://maverickframe.com/blog/sand-ai-magi-latest-version/)
- On Higgsfield: video and sound come out of one generation, with a Sound toggle to turn audio off. Audio covers lip-synced dialogue, SFX, ambience and music. Clips run 4–30 s, output is 1080p only, and there are 6 aspect ratios. References per generation: up to 10 images, 5 videos and 5 audio clips. Start frame with an optional end frame. API access only on the Enterprise plan — [Higgsfield blog](https://higgsfield.ai/blog/higgsfield-magi-2); [Higgsfield help: how do I use MAGI-2](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-magi-2); [Higgsfield magi-2-intro](https://higgsfield.ai/magi-2-intro)
- Higgsfield calls it "exclusively on Higgsfield", but fal, Morphic and others also list it — [Higgsfield blog title](https://higgsfield.ai/blog/higgsfield-magi-2); [fal](https://fal.ai/magi-2); [Morphic](https://morphic.com/resources/models/magi-2)
- Reference limits differ by host. Morphic lists up to 9 images and 3 videos. Audio references reportedly need an image or video reference alongside them — [Morphic](https://morphic.com/resources/models/magi-2); [renoise model page](https://renoise.ai/models/magi-2)
- Sand.ai describes a video-editing mode that is not listed on Higgsfield's MAGI-2 page. MAGI-2 has no edit/extend on the main hosts, unlike Seedance 2.5, HappyWan and Muse Video 2 — [tech-insider](https://tech-insider.org/best-ai-video-platforms-magi-2/); [eachlabs HappyWan vs MAGI-2](https://www.eachlabs.ai/blog/happywan-vs-magi-2); [wavespeed comparison](https://wavespeed.ai/blog/ai-comparisons/magi-2-vs-seedance-2-5-vs-kling-4-0/)
- Every MAGI-2 page exposes a seed — [eachlabs](https://www.eachlabs.ai/blog/happywan-vs-magi-2)

### Inferences
- The Higgsfield `magi_2` endpoint (4–30 s, 1080p only, start/end frame, references, enhance_prompt, seed) matches the Nov 2026 flagship, not the Preview.
- Because the whole clip is generated together (no chunking), a 20–30 s one-take should stay coherent. Several reviews report this (see §2).

### Gaps
- I could not read Sand.ai's own launch post or docs. The full list of aspect ratios was not confirmed (9:16 is supported per the brief and Higgsfield).

## 2. Strengths and weaknesses

### Takeaway
MAGI-2's strengths are prompt fidelity (it follows multi-step and timed shot lists literally), long coherent single takes up to 30 s, timed multi-shot within one clip, 1080p, and a low price. Its weaknesses are image quality (often judged below Seedance 2.5; "oversaturated/digital"), very fast or busy motion, 2D/flat animation in medium and wide shots, small or distant faces and small text turning to mush, layered soundscapes, lip sync (clearly behind Seedance 2.5), and non-English speech, which is unproven for French and officially "harder to elicit" after fine-tuning.

### Cited Findings
**Official (Sand.ai, relayed secondhand) known limitations:**
- Very fast motion can cause trajectory or continuity glitches. Split such action into short cuts — [scenemixer: limitations](https://scenemixer.com/guides/magi-2-limitations/); [GenMix](https://genmix.ai/blog/what-is-magi-2)
- In 2D/hand-drawn animation, medium and wide shots look over-smooth and lose texture. Close-ups hold up better — [cinemadrop review](https://www.cinemadrop.com/blog/magi-2-review); [scenemixer](https://scenemixer.com/guides/magi-2-limitations/)
- Complex soundscapes lack layering and physical realism — [scenemixer](https://scenemixer.com/guides/magi-2-limitations/); [morphic](https://morphic.com/resources/models/magi-2)
- Language: early pre-trained checkpoints spoke dialogue in a target language when told to, but Sand.ai says this became harder to elicit after the aesthetics fine-tuning. A reviewer concludes English dialogue is the safest choice — [magiaimaker review](https://magiaimaker.com/magi-2-review); [GenMix](https://genmix.ai/blog/what-is-magi-2)

**Third-party reported strengths:**
- It follows multi-step prompts more literally and gives fuller performances. Asked for a push-in to a tight close-up, MAGI-2 went tight while Seedance stopped at a medium shot — [veevid MAGI-2 vs Seedance 2.5](https://veevid.ai/blog/magi-2-vs-seedance-2-5); [renoise review](https://renoise.ai/blog/magi-2-review)
- In a 20 s single take with set checkpoints, MAGI-2 hit every one, while HappyWan drifted and skipped one — [renoise HappyWan review](https://renoise.ai/blog/happywan-review)
- Mixed styles stay consistent in one scene. One reviewer had photorealistic people, a 3D-cartoon mole and a claymation knight, and each kept its style. Another reports the 3D aesthetic and fine details held throughout (single tests) — [pwz review](https://pwz.com/blog/magi-2-review); [seeddance review](https://www.seeddance.io/blog/magi-2-review)
- With an image reference, faces and wardrobe stay closer to the source — [youart](https://youart.ai/model/magi-2)
- In one test, a product label with three lines of text stayed correctly spelled (Seedance 2.5 managed it too). Another reviewer says it kept the label readable, small print included — [DomoAI MAGI-2 vs Seedance 2.5](https://www.domoai.app/blog/magi-2-vs-seedance-2-5); [Clipia](https://clipia.ai/en/blog/magi-2-review-video-model-test)
- Hands: little evidence of specific problems. In one typing test, all five models drew believable hands — [cinemadrop](https://www.cinemadrop.com/blog/magi-2-review)

**Third-party reported weaknesses:**
- "On image quality, MAGI-2 is not in the same league as Seedance 2.5." One ranking put Seedance 2.5 > MAGI-2 > Kling 4.0. Another reviewer found the picture oversaturated and digital-looking — [imagine.art review](https://www.imagine.art/insights/magi-2-review); [cinemadrop](https://www.cinemadrop.com/blog/magi-2-review)
- On busy, multipart motion, Seedance pulls ahead. Sports, car chases and busy cartoon scenes are where retries are most likely — [imagine.art](https://www.imagine.art/insights/magi-2-review); [kompozy](https://kompozy.io/reviews/magi-2)
- "The moment a face or a label got small in the frame, it turned to mush." In an animated-photo test, the face drifted older and sharper over the clip — [cinemadrop](https://www.cinemadrop.com/blog/magi-2-review); [Clipia](https://clipia.ai/en/blog/magi-2-review-video-model-test)
- Text is inconsistent. It added unwanted Chinese characters and pseudo-lettering despite a "no text" prompt, and labels get redrawn slightly from frame to frame. The main risks in a 10 s bottle ad were label drift, weak hand–product contact and mistimed audio — [Clipia](https://clipia.ai/en/blog/magi-2-review-video-model-test); [welcome.ai product fidelity](https://www.welcome.ai/content/sandai-magi-2-review-finds-product-fidelity-and-cost-risks-in-ai-video-generation); [buildfastwithai](https://www.buildfastwithai.com/blogs/magi-2-review)
- Morphing: a Higgsfield community post exists specifically to get "MAGI-2 without the morph". One Higgsfield-linked source needed 3–5 generations per usable clip — [Higgsfield @alpius](https://higgsfield.ai/@alpius/blogs/magi-2-without-the-morph-a-free-prompt-skill); [magi-2.run / bottlerocket via search](https://www.bottlerocketcontent.com/what-is-magi-2-sand-ai-30-second-ai-video-clips-with-sound-higgsfield/)
- It sometimes added extra characters in a written one-take, and ignored a wardrobe instruction for a whole clip — [xmk character consistency](https://www.xmk.com/magi/blog/magi-2-vs-seedance-2-5); [seeddance review](https://www.seeddance.io/blog/magi-2-review)
- Lip sync: in Renoise's arena, Seedance 2.5 beat MAGI-2 in 87.5% of lip-sync matchups (image-to-video) — [renoise model page](https://renoise.ai/models/magi-2); [renoise review](https://renoise.ai/blog/magi-2-review)

**Non-English / French speech:**
- No official language list, and no published French speech benchmark. Clipia got one Russian line delivered word for word in a single attempt — [Clipia](https://clipia.ai/en/blog/magi-2-review-video-model-test)
- The only French data point: pwz edited a ~15 s product presentation into French and Italian, and mouth shapes followed the new speech. This used Sand.ai's video-editing mode, not French generated from a text prompt — [pwz review](https://pwz.com/blog/magi-2-review)
- One integrator treats languages other than English and Chinese as unsupported. They call this a cautious guess, not a tested limit — [GitHub Hansora-ai PR #364](https://github.com/Hansora-ai/real-web/pull/364)

### Inferences (applied to the user's ad types)
- **Stylized 3D/cartoon characters (Pixar-like):** Plausible. The 3D style holds, and close-ups suit it. Avoid wide or medium 2D/flat-cartoon shots and fast action. French speech from these characters is the big risk.
- **Songs/music videos:** You can supply the song as an audio reference, which needs an image or video reference too. Singing lip sync is untested, and lip sync in general trails Seedance 2.5. Better for B-roll or performance moods than close-up singing.
- **Voice-over + visuals:** A good fit. Turn Sound off or ask for "no music"/ambience only, add the French VO in post, and use the timed shot list for 20–30 s sequences at 1080p for little money. This avoids its language weakness entirely.
- **Dialogue dramas in French:** A weak fit for in-model speech (language "harder to elicit", lip sync behind competitors). Usable only if you generate silent or ambience-only shots and lip-sync externally.
- **Realistic UGC talking people (French):** Same issue. Faces drift and lip sync is weaker. Not a first choice.
- **Product shot with a labelled bottle:** Mixed. Big, short labels can survive. Small print and labels at a distance tend to drift. Keep the bottle large in frame, use first/last frame plus an image reference, and keep shots short.

### Gaps
- No direct test of French dialogue generated from a text prompt, of singing lip sync, or of 9:16 UGC talking heads. No Reddit or X threads were found (a Reddit-oriented search returned nothing relevant).

## 3. Benchmarks and comparisons (Muse Video 2, HappyWan, Seedance 2.5, Kling 4.0, Veo 3.1)

### Takeaway
MAGI-2 is strong on image-to-video (briefly #1 on Artificial Analysis at launch, about 5th by mid-December) but mid-pack on text-to-video (around #7–#11). On Higgsfield's own blind arena it ranks far below HappyWan and Muse Video 2. Its clear advantages over Muse Video 2 are 1080p (Muse is capped at 720p) and, on some hosts, price. HappyWan wins on length (45 s), number of references (70), and edit/extend.

### Cited Findings
- Artificial Analysis I2V at launch: #1 as of 25 Nov 2026, with Elo 1165 with audio and 1151 without. Another snapshot from 29 Nov gives 1163 vs Seedance 2.5 at 1158, within the margin of error — [alphasignal](https://alphasignal.ai/news/sand-ai-s-magi-2-tops-video-leaderboard-at-one-seventh-bytedance-s-price); [wpnews](https://wpnews.pro/news/sand-ais-magi-2-takes-top-image-to-video-spot-at-a-fraction-of-rivals-price); [AGI Hunt](https://agihunt.info/en/p/1a2500564c5892dd70d875e21ab)
- Later AA I2V v2.1 snapshot (undated): 1156 ±12, rank 5 (range 4–7) — [Artificial Analysis I2V leaderboard](https://artificialanalysis.ai/video/leaderboard/image-to-video)
- AA T2V: #7 at ~1150 in one source. As of December 2026, #11 on T2V with audio and #5 on I2V. HappyWan is #3 on T2V with audio and #1 on I2V. Muse Video 2 is #1 on T2V with audio and #1 in 5 of AA's 6 video boards — [sandbase Dec 2026 leaderboard](https://www.sandbase.ai/blog/december-2026-video-model-leaderboard-2026/); [cined Muse Video 2](https://www.cined.com/meta-muse-video-2-multi-shot-ai-video-with-sound-tops-text-to-video-rankings/)
- Higgsfield Arena (~16 Dec 2026): MAGI-2 985, HappyWan 1148, Muse Video 2 1101. (Another board cited Happy Wan 1157 and Muse 1125 overall.) — [Higgsfield Arena](https://higgsfield.ai/arena?board=video); [sandbase](https://www.sandbase.ai/blog/december-2026-video-model-leaderboard-2026/)
- Renoise blind votes, HappyWan vs MAGI-2 overall: MAGI-2 won 54.2% vs 45.8%. MAGI-2 leads T2V (70.4% vs 46.3%), HappyWan leads V2V (75.6% vs 58.2%), and I2V is about tied. Renoise is a reseller, so this is a vendor source — [dev.to renoise](https://dev.to/renoiseai/same-prompt-is-not-a-benchmark-what-blind-votes-say-about-happywan-vs-magi-2-vs-seedance-25-5f64)
- Muse Video 2 vs MAGI-2: both do 4–30 s. Muse is capped at 720p, while MAGI-2 does 1080p at 25 fps. Muse is stronger at acting and offers edit/extend/continuation. AA lists both at $4.80/min — [Apiyi Muse vs MAGI-2](https://help.apiyi.com/en/muse-video-2-vs-magi-2-differences-scenes-en.html); [HeyGen Muse Video 2 page](https://www.heygen.com/models/muse-video-2); [agentspulse](https://agentspulse.github.io/tutorials/muse-video-2-benchmark/)
- For 1080p/2K output, one commentator recommends MAGI-2, HappyWan or PixVerse V7 over Muse — [sandbase](https://www.sandbase.ai/blog/december-2026-video-model-leaderboard-2026/)
- HappyWan vs MAGI-2 by job (EachLabs, which sells both): HappyWan for edit/extend and for many products or people (70 references vs MAGI-2's 20). MAGI-2 for cheap 1080p drafts, seeded reruns, and long single takes from text. HappyWan reaches 45 s vs MAGI-2's 30 s — [eachlabs](https://www.eachlabs.ai/blog/happywan-vs-magi-2); [oakgen](https://oakgen.ai/blog/happywan-alternatives)
- Vs Seedance 2.5 and Kling 4.0: Seedance reaches 4K and has edit/extend, and Kling has native 4K and commercial camera controls. MAGI-2 is 1080p only. Veo 3.1 appears with a lower Elo and an 8 s maximum — [wavespeed](https://wavespeed.ai/blog/ai-comparisons/magi-2-vs-seedance-2-5-vs-kling-4-0/)
- Sand.ai's own four-task average: Preview 998.5, flagship 1150.3 (self-reported) — [magi-2.si](https://magi-2.si/blog/what-is-magi-2)

### Inferences
- If you want the best overall look or acting, pick Muse Video 2 (or HappyWan). MAGI-2 earns its place when you need 1080p in 9:16, long timed shot lists from text, seeded reproducibility, or a low cost per second.
- Leaderboards move week to week, and MAGI-2's #1 at launch was within the margin of error.

### Gaps
- No French-specific comparison exists for the three models. There is no direct same-prompt test of Muse Video 2 vs MAGI-2 on stylized characters or bottle labels.

## 4. Prompting best practices, pricing and speed

### Takeaway
Write a structured prompt (subject → scene → action → light → camera → sound), with 1–2 actions and one camera move per shot, and timestamped shot lists for anything over 15 s. Quote dialogue lines, name your references explicitly, and say what you want for sound. Turn the enhancer off when you paste a full prompt. On Higgsfield it reportedly costs 2.5 credits/s; the API is about $0.08/s. It is 1080p only (no cheap draft mode), runs one job at a time on credit plans, and can be slow.

### Cited Findings
- Six-part prompt order: subject, scene, action, light, camera, sound. Keep to 1–2 actions and a single camera move per clip. For clips over 15 s, use a timed shot list with plain timestamps ("0–3 seconds: …"), since there is no formal timeline syntax — [Higgsfield MAGI-2 prompt guide](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work); [bottlerocket how-to](https://www.bottlerocketcontent.com/how-to-use-magi-2-higgsfield-multi-shot-timed-cuts-references-start-end-frames/); [xiaohu.ai](https://xiaohu.ai/en/article/magi-2-prompt-guide/)
- Name references in the prompt (Image 1, Video 1, Audio 1). References pin down what text can't describe exactly: a face, a product, a camera move, a soundtrack — [Higgsfield prompt guide](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work); [welcome.ai](https://www.welcome.ai/content/higgsfield-magi-2-video-costs-clip-limits-and-reference-support)
- Enhancer: OFF when you paste a full prompt, ON only for a one-line idea (single source) — [magi2vid prompt guide](https://magi2vid.org/magi-2-prompt-guide)
- Sound: name the sounds you want, or write "no music". Otherwise it picks its own music. Put spoken lines in quotes to get lip sync — [Higgsfield prompt guide](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work); [magi2ai.ai](https://magi2ai.ai/)
- No negative prompt. Put restrictions inside the prompt as explicit "locks" — [Higgsfield @code-oneshot](https://higgsfield.ai/@code-oneshot/blogs/magi-2-how-it-reads-your-prompt-and-the-structure-that-gets-results)
- Test the key ~4 s moment first, then render the full length with the same prompt and seed — [Higgsfield prompt guide](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work)
- Split fast action into short shots that cut on the impact. Prefer close-ups for 2D styles — [scenemixer](https://scenemixer.com/guides/magi-2-limitations/)
- Higgsfield pricing: 2.5 credits/s (10 s = 25 credits, 30 s = 75 credits). Higgsfield estimates ~$1.23 per 10 s and ~$3.69 per 30 s on Plus ($59/month for 1,200 credits). Higgsfield API: $0.08/s. One MAGI-2 job at a time on credit plans, more concurrency on Enterprise — [sulat news](https://news.sulat.com/2026/11/26/higgsfield-magi-2/); [magi-2.run Higgsfield price](https://magi-2.run/blog/higgsfield-magi-2); [camclo3d pricing](https://camclo3d.com/blog/magi-2-pricing)
- Other hosts' credit figures (11 credits/s on Renoise, 16 credits/s vs Seedance 2.5's 158 on another site) use different credit currencies. The relative point is consistent: MAGI-2 costs about 1/6 to 1/10 of Seedance 2.5 and Kling 4.0 per second — [renoise](https://renoise.ai/blog/magi-2-review); [veevid](https://veevid.ai/blog/magi-2-vs-seedance-2-5); [alphasignal](https://alphasignal.ai/news/sand-ai-s-magi-2-tops-video-leaderboard-at-one-seventh-bytedance-s-price)
- Sand.ai API: ~$0.08/s at 1080p. One outlet reported $0.10/s. AA lists $4.80/min, the same as Muse Video 2, vs HappyWan at $12/min — [note.com](https://note.com/techno_news/n/n76aa3076a9dd?hl=en); [llm-stats](https://llm-stats.com/blog/research/magi-2-launch); [sandbase](https://www.sandbase.ai/blog/december-2026-video-model-leaderboard-2026/)
- Speed: generation is slow. Some testers in launch week waited over an hour for a 30 s clip (anecdotal) — [GenMix / scenemixer via search](https://genmix.ai/blog/what-is-magi-2)
- Free plan on Higgsfield: no commercial rights — [tech-insider](https://tech-insider.org/best-ai-video-platforms-magi-2/)

### Inferences
- Since every take renders at 1080p, iterate at 4–5 s with a fixed seed before going to 20–30 s.
- For French ads, write the prompt in English (structure and visuals) and either keep the French spoken line in quotes as a test, or set sound to ambience/"no music" and add the voice in post.

### Gaps
- No reliable render-time figures for typical 5–10 s clips on Higgsfield. No official Higgsfield credit table could be read directly (fetch blocked). No Reddit, X or YouTube user feedback was found through search, and the creator-blog consensus above stands in for it.
