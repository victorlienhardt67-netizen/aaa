# Comparatifs : Meta Muse Video 2 vs MAGI-2 vs Happy Wan / Happy Wan Prime (+ Seedance 2.5/2.6, Kling 4/4.5, Veo 3.1, Gemini Omni)

Recherche du 20 décembre 2026. Note de méthode : la récupération de pages était bloquée pour tous les hôtes depuis cet environnement (artificialanalysis.ai, higgsfield.ai, imagine.art, apiyi.com, sandbase.ai : échec DNS). Tout ce qui suit vient donc de **résumés de recherche** (extraits de pages) et des **fiches modèles de Higgsfield** (lues via le MCP Higgsfield, `models_explore`, sans rien générer). Les chiffres doivent être revérifiés sur les pages d'origine avant d'en faire une décision ferme. Muse Video 2 est sorti le 16/12/2026 : ses classements sont encore instables.

## 1. Classements / arènes (décembre 2026)

### Takeaway
Muse Video 2 est n°1 en text-to-video sur Artificial Analysis (avec et sans audio) et sur Arena (ex-LMArena). En image-to-video, Happy Wan, PixVerse V7 et Muse sont à égalité statistique. MAGI-2 est nettement derrière partout (11e sur AA T2V ; bas sur l'arène Higgsfield). Sur l'arène propre à Higgsfield, c'est Happy Wan qui est en tête.

### Cited Findings
- **AA text-to-video avec audio (AA-Video-T2V v2.1)** : 1. Muse Video 2 (720p) Elo 1260 (IC 95 % 1247–1273, 6 090 échantillons) ; 2. PixVerse V7 1209 ; 3. HappyWan 1197 ; 4. Agnes Video 3.0 Preview 1174 — [AA T2V (extrait de recherche)](https://artificialanalysis.ai/video/leaderboard/text-to-video) ; mêmes trois premiers au relevé du 19/12 par [Sandbase](https://www.sandbase.ai/blog/december-2026-video-model-leaderboard-2026/)
- MAGI-2 : 11e, Elo 1149, sur ce même tableau (relevé du 19/12) — [Sandbase](https://www.sandbase.ai/blog/december-2026-video-model-leaderboard-2026/), repris par [BeatAPI](https://beatapi.io/muse-video-2-api)
- Relevé du 17/12/2026 à 09:18 sur le même tableau : Seedance 2.5 1151 (9e) ; Gemini Omni Flash 1.2 1148 (13e) ; Kling 4.0 1143 (15e) ; Seedance 2.0 1135 (16e). **Veo 3.1 : aucune entrée trouvée** sur AA dans ces résultats — [benchmarklist / AA scrape](https://benchmarklist.com/arenas/artificial_analysis_text_to_video/)
- **AA text-to-video sans audio** : Muse Video 2 (720p) 1er, Elo 1248 — [benchmarklist](https://benchmarklist.com/benchmarks/artificial_analysis_text_to_video/) (extrait de recherche ; pas vérifié sur la page)
- **AA image-to-video** : HappyWan 1186, PixVerse V7 1186, Muse Video 2 1185, donc dans les marges d'erreur ; MAGI-2 « un peu derrière » (aucun chiffre trouvé) — [AA I2V](https://artificialanalysis.ai/video/leaderboard/image-to-video) ; [buildfastwithai](https://www.buildfastwithai.com/blogs/muse-video-2-review)
- AA édition vidéo : Muse Video 2 1er à 1255 (une seule source) ; un média affirme que Muse est 1er sur 5 des 6 tableaux vidéo d'AA (non vérifié) — [Cryptobriefing](https://cryptobriefing.com/meta-muse-video-2-tops-leaderboards/)
- **Arena (ex-LMArena), text-to-video** : Muse Video 2 1er à 1 595, avec 56 points d'avance ; HappyWan et MAGI-2 hors du top 15 au relevé du 16/12 (blog tiers) ; Arena image-to-video : Muse 1er à 1 580 — [arena.ai](https://arena.ai/leaderboard/video/text-to-video) ; [agentspulse](https://agentspulse.github.io/tutorials/muse-video-2-benchmark/). Faible nombre de votes signalé (~1 300).
- **Higgsfield Arena (votes à l'aveugle, plateforme qui héberge ces modèles)**, tableau « New Releases » : Happy Wan 1er, 1148 ±10, 69,2 % de victoires ; MAGI-2 985 ±7, 47,8 % — [Higgsfield Arena](https://higgsfield.ai/arena). Happy Wan 1er et MAGI-2 4e au 8/12 — [DataCamp](https://www.datacamp.com/blog/happy-wan)
- Happy Wan (nom de code « Black Falcon ») bat Seedance 2.5 dans 59,47 % de 6 938 duels sur Higgsfield Arena (4 126 contre 2 812) — [Screenweaver](https://www.screenweaver.ai/blog/happy-wan-vs-seedance-2-5) ; [communiqué](https://www.financialcontent.com/article/247pressrelease-2026-12-9-happywan-ai-video-generator-tops-seedance-25-in-blind-tests-45-second-scenes-70-references-33-lower-cost) (communiqué = source promotionnelle)
- Le tableau a beaucoup bougé ce mois-ci : un modèle anonyme, « Kung Fu Santa Preview », était en tête à 1209,3 le 14/12 — [FourWeekMBA](https://fourweekmba.com/ai-anonymous-kung-fu-santa-tops-ai-video-board-by-12-points/)

### Inferences
- Sur les arènes indépendantes (AA, Arena), Muse Video 2 a une avance claire en text-to-video (~50 Elo). Cette avance disparaît en image-to-video, le mode le plus proche d'une prod pub partant de frames validées.
- MAGI-2 n'est en tête d'aucun classement trouvé. Son argument est le prix et la 1080p, pas la qualité.
- Kling 4.0, Gemini Omni Flash 1.2 et Seedance 2.5 sont groupés autour de 1143–1151 Elo, à ~110 points sous Muse en T2V.

### Gaps
- Aucun classement trouvé pour Happy Wan **Prime** séparément, Seedance 2.6, Kling 4.5 ni Veo 3.1 sur AA en décembre 2026.
- Les classements AA restreints à la voix ou au lip-sync, ou par langue, n'ont pas pu être consultés (pages bloquées). Les Elo d'arène sont des préférences globales, pas des scores de lip-sync ([OrcaRouter](https://www.orcarouter.ai/blog/muse-video-2-vs-seedance-2-5)).

## 2. Tests côte à côte : qui gagne quoi

### Takeaway
Aucun test systématique ne compare les trois modèles en français. Tendances :
- **Muse Video 2** : jeu d'acteur, expressions, voix cohérente par personnage, édition et extension. Limites : 720p, voix parfois plates ou faibles, pas d'image de départ.
- **Happy Wan** : plans longs jusqu'à 45 s, 50 références, plans les plus « riches », bons labels *si* la 1re frame montre le produit, et audio/lip-sync mieux noté que Seedance 2.5 dans plusieurs arènes.
- **MAGI-2** : 1080p à bas coût, mais image et lip-sync jugés inférieurs, et rendus lents.

### Cited Findings
**Spécifications sur Higgsfield** (fiches modèles lues via le MCP Higgsfield le 20/12/2026) :
- Muse Video 2.0 : 4–30 s, **720p uniquement**, audio natif, modes generate / video_edit / video_extend. Médias : jusqu'à 20 images de référence, 5 vidéos (30 s au total), 5 audios. **Pas de rôle `start_image`/`end_image`** : on ne peut pas imposer une première frame exacte. Formats dont 9:16. Libellé Higgsfield : « Only when the user asks for Meta Muse Video 2.0 ».
- MAGI-2 (Sand AI) : 4–30 s, **1080p uniquement**, audio natif, start/end frame (non combinables avec des références), 10 images, 5 vidéos, 5 audios de référence, seed. Libellé Higgsfield : « Lower-cost video with native audio… Fixed output resolution, slower renders ».
- Happy Wan / Happy Wan Prime (fournisseur affiché « Falcon ») : **2–45 s**, 480p/720p/1080p (Prime : + 4K et HDR), audio natif, start/end frame (non combinables avec des références), jusqu'à **50 images**, 10 vidéos (45 s au total), 10 audios de référence, generate / edit / extend.
- Le modèle vidéo par défaut de Higgsfield (`auto`) est **Seedance 2.6** (4–30 s, 720p/1080p/4K, jusqu'à 30 images de référence). Kling 4.5 Preview : 3–45 s, recommandé par Higgsfield pour « anime video from text alone », pas avec des images de référence.

**Muse Video 2** :
- Higgsfield le présente comme « one model for your whole feed » : cinéma/VFX, culture internet, animation, pubs, POV. Il tient « 30 seconds, one take », « 100+ match cuts with the same character » et met chaque costume sur la bonne personne — [Higgsfield sur X](https://x.com/higgsfield_ai/status/2133409368335159621) ; [thread](https://x.com/higgsfield_ai/status/2133409592092794989) (promotionnel)
- Billet de lancement Higgsfield : bons résultats sur le jeu, l'expression faciale et le dialogue naturel ; chaque personnage garde une voix cohérente. Faiblesses avouées : action, manipulation d'objets, dérive du visage et du corps — [Higgsfield blog](https://higgsfield.ai/blog/muse-2-0-on-higgsfield) (extrait de recherche)
- Avis indépendant de Sequencer : retenue et justesse dans les petits gestes en animation, bon suivi des consignes, mais pas présenté comme du niveau Pixar ; styles 2D à plat, gravure sur bois et peinture à l'huile montrés par Higgsfield — [Sequencer](https://sequencer.media/posts/model-reviews/muse-video-2)
- MindStudio (test) : le lip-sync tient, mais le jeu est plus plat et générique sur un prompt simple. Multilingue testé en anglais, espagnol et allemand, **pas en français** — [MindStudio](https://www.mindstudio.ai/blog/meta-muse-video-2-release) ; [MindStudio MCP](https://www.mindstudio.ai/blog/meta-muse-video-2-claude-mcp)
- Anecdotes : un utilisateur Reddit trouve l'image et le son impressionnants mais les voix humaines faibles ; un autre préfère Muse à HappyWan sur un timelapse (environ 0,6 $ la vidéo) — [AGI Hunt (résumé de posts Reddit)](https://agihunt.info/en/e/1a28158559fa71152cb4be93e3f). Des créateurs saluent le réalisme des accents et les micro-expressions — [AGI Hunt](https://agihunt.info/en/e/1a2870e2e75d7f2982ec3ccaedb). Un créateur sur X juge l'identité inégale : un personnage tient d'un plan à l'autre, l'autre est « recasté » (rapporté par le résumé de recherche Higgsfield/X).
- Gilles Guerraz (créateur) : plus de « meilleur modèle », chacun gagne ailleurs ; pour Muse, c'est le jeu d'acteur qui le frappe — [X](https://x.com/gillesguerraz/status/2133648217438847404) (anecdote)
- Un critique rapporte que Meta reconnaît une synchro audio-vidéo « pas encore au point » et conseille une relecture humaine du lip-sync — [OrcaRouter](https://www.orcarouter.ai/blog/muse-video-2-vs-seedance-2-5)
- Positionnement : scènes multiples, retouches par texte et extensions, contre HappyWan pour les plans longs et le travail lourd en références — [Apiyi](https://help.apiyi.com/en/muse-video-2-happywan-key-differences-3-scenarios-en.html)
- Prix : ~0,01 $/s en 720p chez un revendeur contre ~0,07 $/s pour HappyWan ; une autre source donne 0,08 $/s chez Meta en direct. Les prix varient selon le fournisseur — [BeatAPI](https://beatapi.io/muse-video-2-api)
- Test pub produit Muse contre Seedance 2.5 (« Meta's $2.40 AI video ») : existe, mais le résultat n'a pas pu être lu — [Kingy.ai](https://kingy.ai/blog/muse-video-2-vs-seedance-2-5-product-ad-test/)

**Happy Wan** :
- Guide Higgsfield : points forts = mouvements de caméra, action, éléments naturels, plans-séquences. Faiblesses = petits détails (mains) et **cohérence de style d'une génération à l'autre** — [Higgsfield prompt guide](https://higgsfield.ai/blog/happy-wan-prompt-guide) (extrait)
- Revue Higgsfield : décors les plus riches et blague la plus claire, mais action plus raide — [Higgsfield guide Muse](https://higgsfield.ai/guides/muse-video-2) (via résumé)
- Labels produit (tests de blogs) :
  - Viroo : Happy-Wan rend l'étiquette la plus propre face à Seedance 2.5 et Wan 3.0 ; petit raté de logique en multi-plans ; les trois modèles gardent visage et tenue sur 3 plans — [Viroo](https://viroo.ai/blog/happy-wan-vs-seedance-2-5-vs-wan-3)
  - Segmind : label tenu dès la 1re frame, même verre d'un plan à l'autre, mais tendance à inventer du texte et des vêtements — [Segmind](https://blog.segmind.com/seedance-2-5-vs-happywan-both-tested-with-detailed-pricing-and-features-comparison/)
  - Test UGC 9:16 en références seules : texte charabia inventé sous le label et forme de canette modifiée ; propre quand la 1re frame montre déjà le produit — [résumé de recherche, revues HappyWan](https://promptslove.com/blog/happywan-review/)
  - Leadde : produit cohérent mais petites erreurs de lettrage dans une pub café — [Leadde](https://leadde.ai/blog/happywan-review)
- Cohérence : préférence de cohérence sur Higgsfield Arena de 64,8 % pour HappyWan contre 54,4 % pour Seedance 2.5 — [Leadde](https://leadde.ai/blog/happywan-review). Virse cite pourtant la dérive des détails de personnage comme défaut — [Virse](https://www.virse.ai/blog/happywan-review)
- Audio et lip-sync face à Seedance 2.5, chiffres contradictoires :
  - BeatAPI : « Audio & Lip Sync » 68 % contre 54 % dans un relevé, 66 % contre 59 % dans un autre — [BeatAPI](https://beatapi.io/blog/happywan-vs-seedance-2-5)
  - Atlas Cloud : 81 % de victoires sur l'audio (dialogue, lip-sync, musique) ; lip-sync jugé correct sur les deux — [Atlas Cloud](https://www.atlascloud.ai/blog/tips/happywan-vs-seedance-2-5-review)
  - En sens inverse, PixVerse donne l'avantage acting/lip-sync à Seedance 2.5 — [PixVerse blog](https://pixverse.blog/en/blog/happywan-vs-seedance-2-5-45-second-ai-video/)
  - Renoise (taux de victoire sur des briefs lip-sync) : Seedance 2.5 77 %, Wan 3.0 69 %, MAGI-2 56 % — [Renoise](https://renoise.ai/blog/magi-2-review)
- Le test multilingue d'Atlas (« hello » en 8 langues) **n'inclut pas le français** — [Atlas Cloud](https://www.atlascloud.ai/blog/tips/happywan-vs-seedance-2-5-review)
- Prime : plus rapide et plus cher. Coût annoncé : 23,75 crédits par 5 s en 720p et 46,25 en 1080p selon le blog Higgsfield ; un tiers annonce 15 et 32,5 — [Higgsfield blog](https://higgsfield.ai/blog/happy-wan-on-higgsfield) ; [toolcolumn](https://www.toolcolumn.com/learn/higgsfield-happy-wan-credits-and-pricing) (conflit, à vérifier au bouton Generate). 4K et HDR sur Prime — [changelog Higgsfield](https://higgsfield.ai/changelog)

**MAGI-2** :
- Lip-sync contesté : Imagine.art y voit un point fort ; Renoise mesure 56 % de victoires sur le lip-sync contre 77 % (Seedance 2.5) ; Cinemadrop trouve les voix plus synthétiques que chez les meilleurs — [Imagine.art](https://www.imagine.art/insights/magi-2-review) ; [Renoise](https://renoise.ai/blog/magi-2-review) ; [Cinemadrop](https://www.cinemadrop.com/blog/magi-2-review)
- Langues : aucune liste officielle. Le russe fonctionne (Clipia) ; anglais, espagnol et chant d'après un testeur Higgsfield ; japonais et coréen montrés par des créateurs. **Rien sur le français** — [Clipia](https://clipia.ai/en/blog/magi-2-review-video-model-test) ; [Cinemadrop](https://www.cinemadrop.com/blog/magi-2-review)
- Image sursaturée et d'aspect « digital », « pas dans la même ligue » que Seedance 2.5 (Clipia) ; même personne dupliquée dans un plan multi-références (CatClaw) ; petit texte faible (Imagine.art) ; ~10 min de rendu pour 30 s (revue sponsorisée) ; dérive du label et contact des mains faible (Welcome.ai) — [Clipia](https://clipia.ai/en/blog/magi-2-review-video-model-test) ; [CatClaw](https://www.catclaw.ai/guides/magi-2-review-vs-seedance-2-5) ; [Welcome.ai](https://www.welcome.ai/content/sandai-magi-2-review-finds-product-fidelity-and-cost-risks-in-ai-video-generation) ; [Scenemixer](https://scenemixer.com/guides/magi-2-limitations/)
- Coût : ~0,08 $/s (10 s = 0,80 $) — [Welcome.ai](https://www.welcome.ai/content/sandai-magi-2-review-finds-product-fidelity-and-cost-risks-in-ai-video-generation). Renoise donne 11 crédits/s — [Renoise](https://renoise.ai/blog/magi-2-review)
- Apiyi et Imagine.art le classent comme le plus adapté aux dialogues lip-syncés en 1080p — [Imagine.art](https://www.imagine.art/insights/meta-muse-vs-ai-models-2026). Cela contredit les mesures de Renoise.

**Contexte : Seedance, Kling, Veo, Omni** :
- Flixly (3 prompts, 8 s, 720p) : Seedance 2.5 donne le dialogue le plus naturel ; Kling 4.0 suit le mieux les consignes de caméra — [Flixly](https://www.flixly.ai/blog/kling-4-vs-kling-3-vs-seedance-2-5-vs-veo-3-1)
- Fuser : Veo 3.1 recommandé pour une personne qui parle face caméra ; Veo est limité à 8 s par génération, contre 30 s pour Seedance 2.5 — [Fuser](https://fuser.studio/articles/seedance-vs-kling-vs-veo) ; [Hexcoded](https://hexcoded.ai/blog/model-choice-dialogue-scene)
- Une page tierce, marketing, attribue 11 langues au lip-sync multilingue de Seedance 2.5 et aucune donnée à Muse — [musevideo2.tv](https://musevideo2.tv/) (à prendre avec prudence)

### Inferences (par cas d'usage de la marque, à tester)
1. **Voix off + visuels illustrés** : la voix est faite à part (ElevenLabs), donc pas besoin de lip-sync. Les critères deviennent l'image et le style. Muse (1er en T2V, styles 2D/peinture) ou Happy Wan (I2V à égalité, start_image possible pour animer une frame validée) conviennent. L'absence de `start_image` chez Muse le rend moins pratique pour animer une illustration exacte.
2. **Clip sur chanson, mêmes personnages et lieux sur beaucoup de plans** :
   - Happy Wan offre le plus de références (50 images, 10 audios) et prend l'audio en référence.
   - Muse revendique plus de 100 match cuts avec le même personnage, mais des créateurs signalent des « recasts ».
   - Higgsfield admet que Happy Wan est faible en cohérence de style d'une génération à l'autre. À tester des deux côtés.
3. **Personnages 3D/Pixar qui parlent français** : aucune preuve publiée pour aucun des trois. Muse est le plus vanté pour le jeu d'acteur, mais Sequencer est réservé sur le niveau Pixar. Test A/B en français indispensable.
4. **Dramas dialogués** : le jeu et la voix cohérente par personnage favorisent Muse (mais 720p, voix parfois plates). Les chiffres d'arène sur l'audio favorisent Happy Wan contre Seedance 2.5. MAGI-2 est le moins bien noté en lip-sync mesuré (56 %).
5. **UGC réaliste qui parle français** : rien de spécifique au français. Les blogs penchent pour Veo 3.1 (limité à 8 s) et Seedance 2.5 pour le face caméra. Des commentaires Reddit jugent les voix humaines de Muse faibles. Si l'on garde la voix ElevenLabs, Sync Lipsync 3 est disponible sur Higgsfield en post-production.
6. **Plan produit avec label lisible** : Happy Wan avec **la 1re frame qui montre déjà le produit** a les meilleurs retours (Viroo, Segmind), mais invente du texte en références seules. Muse ne peut pas imposer une 1re frame (fiche Higgsfield). MAGI-2 a des dérives de label signalées. Prime en 1080p/4K aide la netteté du texte.
- Prix : MAGI-2 et Muse sont annoncés moins chers que Happy Wan selon les revendeurs ; sur Higgsfield, comparer en crédits au moment de générer.

### Gaps
- **Aucun test publié sur la qualité du français parlé** (prononciation, accent, lip-sync) pour Muse Video 2, MAGI-2 ou Happy Wan. Les tests multilingues trouvés couvrent anglais, espagnol, allemand, russe, japonais et coréen, mais jamais le français.
- Aucun test côte à côte publié réunissant Muse + MAGI-2 + Happy Wan sur un même prompt. Les pages Apiyi de comparaison par paires n'ont pas pu être lues en entier.
- Aucun thread Reddit (r/aivideo, r/HiggsfieldAI) lu directement : seulement un résumé tiers (AGI Hunt).
- Aucun test de rendu stylisé façon Pixar avec dialogue pour aucun des trois.
- Les résultats détaillés du guide Higgsfield « Muse Video 2 tested vs Seedance 2.5 » (30 scènes) et du test pub produit Kingy.ai n'ont pas pu être lus.

## 3. Recommandations et presets Higgsfield

### Takeaway
Les libellés internes de Higgsfield désignent **Seedance 2.6 comme modèle par défaut** pour la vidéo générale et multi-références. Muse ne sert que si on le demande. MAGI-2 est classé option « moins chère, plus lente, 1080p fixe ». Le marketing Higgsfield pousse Muse comme modèle polyvalent, et son arène place Happy Wan en tête.

### Cited Findings
- Libellé Higgsfield pour `auto` = Seedance 2.6 : « General text-to-video and video from reference images…, multi-shot continuity » ; Muse : « Only when the user asks for Meta Muse Video 2.0 » ; MAGI-2 : « Lower-cost… Fixed output resolution, slower renders » ; Kling 4.5 Preview : « Only for an anime video from text alone » — fiches du catalogue de modèles vidéo Higgsfield (MCP `models_explore`, consultées le 20/12/2026)
- Ad Multiplier (presets pub Higgsfield) tourne sur Seedance 2.5 ; Marketing Studio propose des « one-click product ads » — même catalogue
- Marketing Higgsfield sur Muse : « #1 in Text-to-Video on the Arena, one model for your whole feed » — [X Higgsfield](https://x.com/higgsfield_ai/status/2133409368335159621)
- Higgsfield Arena : Happy Wan 1er des « New Releases » — [Higgsfield Arena](https://higgsfield.ai/arena)

### Inferences
- Higgsfield ne recommande aucun modèle pour un cas précis entre Muse, MAGI-2 et Happy Wan. Ses outils publicitaires (Ad Multiplier) restent bâtis sur Seedance.

### Gaps
- Pas trouvé de preset Higgsfield spécifique Muse, MAGI-2 ou Happy Wan pour la pub ou l'UGC. Les pages Higgsfield n'ont pas pu être lues (hôte bloqué).

## 4. Qualité du français / multilingue

### Takeaway
Il n'existe aucune preuve publiée, systématique ou même anecdotique, de la qualité du français parlé pour Muse Video 2, MAGI-2 ou Happy Wan au 20/12/2026. Il faut tester soi-même.

### Cited Findings
- Muse : Meta revendique le multilingue avec lèvres synchronisées ; tests MindStudio en anglais, espagnol et allemand, pas en français — [MindStudio](https://www.mindstudio.ai/blog/meta-muse-video-2-claude-mcp)
- MAGI-2 : pas de liste officielle ; russe, espagnol, japonais et coréen rapportés ; « every review tests English speech only » selon Clipia — [Clipia](https://clipia.ai/en/blog/magi-2-review-video-model-test) ; [Cinemadrop](https://www.cinemadrop.com/blog/magi-2-review)
- Happy Wan : test « hello » en 8 langues sans le français — [Atlas Cloud](https://www.atlascloud.ai/blog/tips/happywan-vs-seedance-2-5-review)
- Seedance 2.5 : 11 langues de lip-sync annoncées par une page tierce — [musevideo2.tv](https://musevideo2.tv/) (promotionnel)

### Inferences
- Pour les formats où le français doit être parfait (UGC, dramas), le plus sûr reste une voix ElevenLabs en master, puis la vidéo synchronisée dessus (références audio supportées par Muse, MAGI-2 et Happy Wan, ou lip-sync en post-production), plutôt que de compter sur la voix native.

### Gaps
- Pas de données sur l'accent, la prosodie ni la diction française pour aucun des modèles, ni sur une voix de femme de plus de 50 ans en français.
