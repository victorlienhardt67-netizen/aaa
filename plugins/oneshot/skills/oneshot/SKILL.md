---
name: "oneshot"
description: "Prods oneshot Lynae : Muse Video 2 pour les plans où quelqu'un parle à l'écran, Happy Wan 720p pour tous les plans muets (chansons, visuels de voix off, inserts, b-roll). Pubs voix off + visuels (voix Flora), pubs et clips sur chanson, persos stylisés qui parlent, dramas à voix françaises, humains réalistes / UGC qui parlent. Une voix Flora par perso ou narrateur (3 propositions, une validée), reprise en voix off et en référence audio de Muse. Au début, question « FR seul ou FR + 4 langues (IT, EN UK, ES, DE) » : si 4 langues, traduction préparée pendant la prod FR et livrée dans la foulée (annexe G). Déclencher sur « one shot », « oneshot », « drama », « clip musique », « réaliste », « UGC » ou un brief de concept vidéo."
---

# Oneshot — pubs narratives Muse 2 + Happy Wan, en une heure

Mis à jour le 20/12/2026 (décisions de Victor, après le banc d'essai Muse / MAGI-2 / Happy Wan du même jour) :
- **Plan où quelqu'un parle à l'écran → Muse Video 2** (`muse_video_2_0`, Meta) : le meilleur jeu d'acteur et la voix copiée depuis un extrait.
- **Plan où personne ne parle → Happy Wan 720p** (`happy_wan`, `resolution: 720p`), le moteur par défaut : chansons, visuels d'une voix off, inserts, b-roll, plans muets d'un drama. Moins cher que Muse hors promo.
- **MAGI-2** (`magi_2`, 1080p) : alternative pour un plan muet que Happy Wan rate deux fois (étiquette floue en mouvement, décor qui dérive).
- Le moteur se choisit **plan par plan** : une même vidéo mélange les deux.
- **Kling 3, Kling 4, Omni 1.2 et Seedance ne sont plus utilisés.** Le skill `oneshot-fr` est retiré : tout passe ici.

Version précédente (16/11/2026) bâtie sur l'analyse des ~30 dernières prods oneshot (Pixar « sœur du Brésil », pâte à modeler, C87 à C90, papier découpé, entrepôt Anne, marionnette 10 000 pas, Air France, hooks cartoon, UGC 50 ans, UGC VIP, naturo forêt, petits ouvriers…). La prod « petits ouvriers » a pris 2 h 15 ; la même avec ce skill vise **1 h à 1 h 15**, file vidéo comprise.

## Les moteurs : ce qu'il faut savoir

### Muse Video 2 (plans parlés)

- `model: muse_video_2_0`, `mode: generate` (aussi `video_edit` et `video_extend` : une seule vidéo en référence), `duration` **4 à 30 s** (entier), `aspect_ratio: 9:16`. Sortie **720p, 24 i/s, son généré** (voix, bruitages, ambiance).
- Références : `image_references` (20 max), `video_references` (5 max, 4 s minimum chacune, 30 s au total), `audio_references` (5 max). Dans le prompt : **@Image1, @Image2…, @Audio1…**, dans l'ordre où elles sont passées.
- **Pas de rôle `start_image`** sur Higgsfield. Quand une frame de départ est retenue (étape 1c), elle est passée en @Image1 avec `The video opens exactly on @Image1` (même cadre, même décor, mêmes persos).
- **Voix copiée depuis un extrait** : `in the voice from @Audio1`. Muse ne lit que les 30 premières secondes d'un audio ; 10 à 15 s suffisent. Validé le 20/12/2026 : extrait Ingrid (Flora, 14 s) + perso Pixar en @Image1, réplique différente de l'extrait → voix reprise, validée par Victor (« c'est top »). Toujours écrire la réplique : sans texte, le perso peut répéter les mots de l'extrait.
- **Coût : 1 crédit/s pendant la promo de lancement** (vérifié le 20/12, 9:16 ; promo annoncée jusqu'au 22/12). **Prix normal annoncé : 2,75 crédits/s** (≈ 0,14 €/s), non vérifié : refaire un `estimate_video_cost` après le 22/12 et corriger ce skill.
- Rendu : ~2 min pour 8 s, ~3 min pour 10 s.
- Pas de guide officiel de Meta ; les conseils de prompt (plans à timecodes, répliques entre guillemets, ~2,5 mots/s, un mouvement de caméra par plan, texte exact entre guillemets) viennent des guides de revendeurs (Runware, Poyo) : noter en étape 8 ce qui se confirme chez nous.

### Happy Wan (plans muets, moteur par défaut)

- `model: happy_wan`, `mode: generate`, **`resolution: 720p`** (même définition que Muse et que la livraison), `aspect_ratio: 9:16`, `duration` **2 à 45 s** (entier).
- Médias : `start_image` (vraie frame de départ), `end_image`, `image_references` (50 max), `video_references` (10 max, 45 s au total), `audio_references` (10 max). **`start_image` et `end_image` ne se combinent pas avec des références** (contrainte du modèle) : un plan à frame de départ ne reçoit rien d'autre, la frame doit donc déjà contenir le flacon, les persos et le décor justes. Dans le prompt : @Image1, @Image2… comme avec Muse.
- **Coût : 2 crédits/s en 720p** (≈ 0,10 €/s ; 1080p : 4/s). `generate_audio: false` **ne baisse pas le prix** (vérifié le 20/12 : 10 s = 20 crédits avec ou sans son) ; le laisser à `false` pour les plans muets, le son ne sert pas au montage.
- Ajoute parfois une musique de lui-même : toujours écrire `No music` dans le prompt.
- Rendu : ~6 min pour 8 s (le plus lent des trois) : lancer les plans muets **en premier**.
- Banc d'essai du 20/12 : étiquette du flacon lisible mais un peu floue en mouvement ; décor un peu moins fidèle que MAGI-2. Flacon en gros plan : caméra quasi fixe, ou frame de départ, ou MAGI-2.

### MAGI-2 (alternative pour un plan muet)

- `model: magi_2`, 4 à 30 s, **1080p seulement**, 25 i/s, **2,5 crédits/s** (≈ 0,125 €/s). Accepte `start_image`, `end_image`, `image_references` (10), `seed`, `enhance_prompt` (mettre `false`).
- Au banc d'essai : le décor le plus respecté. Ne pas l'utiliser pour faire parler en français (Sand AI dit lui-même que le non-anglais est plus difficile).
- Seulement quand Happy Wan a raté un plan deux fois, en le disant à Victor.

### Coût d'une prod type (250 s de clips)

| Tout en… | Crédits | € |
|---|---|---|
| Happy Wan 720p | 500 | ≈ 25 € |
| MAGI-2 | 625 | ≈ 31 € |
| Muse (prix normal annoncé) | 690 | ≈ 34 € |
| Muse (promo) | 250 | ≈ 12,50 € |

Le plan de prod chiffre chaque moteur sur ses propres secondes (plans parlés × tarif Muse + plans muets × 2).

## Où partait le temps (mesuré)

| Cause | Temps perdu | Règle qui l'évite |
|---|---|---|
| Recoder transcription, découpe, sous-titres, montage à chaque prod (13/15) | 20-30 min | `montage.py` en annexe B, copié tel quel |
| Rendu lent : 5 min par version, upscale 1080 inutile | 25-40 min | rendu optimisé 720p natif : **~2 min par version**, 5 versions + zip en 11 min (testé le 16/11, identique à l'œil) |
| Zip au-dessus de la limite d'envoi (**400 Mio**, pas 500) | 10-20 min | débit calculé pour que tout tienne dans un zip ≤ 380 Mio |
| Images prêtes sur Higgsfield mais montrées après tout le lot + planche | ~5 min par lot | projet Higgsfield par prod (Victor voit tout en direct) + planches par groupe |
| Flacon : taille, étiquette, générique, pipette (14/15) | 1-2 rondes | flacon stylisé fait en premier, validé, réutilisé |
| Clips figés ou faux raccords (7/15) | 1 ronde (10-15 min de file) | « mouvement continu », QA auto à réception de chaque clip |
| Moteur et méthode redemandés / changés en cours de route | 1 ronde | une seule salve de questions + plan de prod validé avant la 1re image |
| Assets demandés tard (page produit, flacon) | 5-10 min | inventaire à l'étape 0 |
| Attendre sans rien faire pendant la file vidéo | 10-20 min | transcription, découpe, sous-titres préparés pendant la file |

Whisper n'est **pas** un goulot : ~30 s par chanson de 2 min 40 (modèle `small`, machine à 2 cœurs). La machine n'a que 2 cœurs : tout calcul se fait **pendant** la file vidéo, jamais après.

## ÉTAPE 0 — Lire et inventorier (5 min, sans rien demander)

1. Lire `references/learnings.md` (journal, bibliothèque des flacons stylisés, **bibliothèque des voix validées**) et la mémoire Lynae.
2. **Inventaire des assets** avant d'en demander un : `manage_reference_elements list`. Elements Lynae connus :
   - flacon nouvelle formule `LYNAE-Complexe-Drainant` `118bae45-d882-4866-b9ed-8e4a14a1ed01` (photo face : media `871186a4-8bc8-4269-8602-93aba93f5b89`) ;
   - page produit validée `COUL-PageProduit` `f79aa17f-c7f1-43b8-b299-8cbd9e331b91` (media `b66c7ee6-42a5-4c1c-b524-e9056fb5a7e8`) : la page n'est pas en ligne, on l'adapte au style du concept (jamais une page inventée, jamais trop réaliste dans un concept cartoon) ;
   - **flacons déjà stylisés** (bibliothèque, à réutiliser tels quels si le style correspond) : N&B années 30 = job `e45f3d36-0d7f-45ed-a93b-28117229a96f`. Ajouter chaque nouveau flacon validé dans `references/learnings.md` (style → job id).
   - **voix déjà validées** (bibliothèque de `learnings.md`) : un perso qui revient (Anne…) garde sa voix, sans nouvelles propositions.
   - asset cité introuvable : `conversation_search` avant de le demander.
3. Pipette Lynae : poire noire à presser, tube verre court, liquide couleur miel. Flacon ~11 cm compte-gouttes compris : plus petit qu'une main.
4. **Projet Higgsfield de la prod** : `list_workspaces` puis `create_project` (nom = code concept, ex. `C-PETITS-OUVRIERS`), et `folder_id` sur **toutes** les générations. Victor garde le projet ouvert sur Higgsfield et voit chaque image et chaque clip à la seconde où ils sortent. Lui donner le nom du projet dans le premier message. Pour les voix : un projet Flora au même nom.
5. Lancer **en arrière-plan** : `pip install --break-system-packages faster-whisper soundfile` si absent, `python3 montage.py prod.json transcribe` dès que les pistes sont là, planche contact de la vidéo source (1 image / 3 s).
6. Tout ce qui manque (chansons, VO, source, titre du brief) est demandé **dans la salve unique de l'étape 1**, jamais au fil de l'eau.

## ÉTAPE 1 — Une salve de questions, puis le plan de prod

### 1a. Les questions (une seule `AskUserQuestion`, toujours au début)

- **Le moteur ne se demande plus** : Muse 2 pour chaque plan où quelqu'un parle à l'écran, Happy Wan 720p pour tous les autres (voir plus haut).
- **Si le brief ressemble à un drama** (une fiction où des personnages se parlent à l'écran, sans voix off ni chanson) : le faire confirmer d'une question, « C'est un drama avec voix françaises, persos qui parlent ? ». Si oui, suivre la **BRANCHE DRAMA (annexe D)**.
- **Si réaliste** (un humain réaliste qui parle à l'écran : UGC au téléphone, présentatrice, témoignage, expert, Anne) : pas de question, **BRANCHE RÉALISTE (annexe F)**. Incrustation sur un b-roll ou une page : la personne sur fond vert (méthode UGC VIP du 16/10). Aucun texte.
- **Toujours, à chaque nouvelle vidéo : « Français seulement, ou français + les 4 langues (IT, EN UK, ES, DE) ? »** C'est cette réponse qui décide de la traduction : si c'est les 4 langues, **annexe G**, préparée pendant la prod FR et lancée sans autre question dès la validation FR. Dans la même salve, si c'est les 4 langues : les verbatims traduits sont-ils déjà prêts (sinon Claude traduit) ; pour une chanson, Victor fera-t-il les versions Suno des 4 langues pendant la prod FR.
- Seulement si indécidable depuis le brief : le reste (2 questions de plus max, recommandation en premier).
- Ne jamais redemander ce que le brief ou Victor a déjà dit.

### 1b. Reconnaître le type (sans demander)

Cinq types de vidéos. Le moteur suit le plan : **quelqu'un parle → Muse 2 ; personne ne parle → Happy Wan 720p**.

| Type | Reconnaître | Comment on procède |
|---|---|---|
| **Voix off + visuels** | une voix off sur des plans illustrés | voix off **Flora**, posée au montage ; plans **Happy Wan** sans parole. Selon le concept, des persos parlent aussi à l'écran (vidéo mixte, voir plus bas) : ces plans-là en Muse |
| **Chanson** (pub hooks + body sur pistes Suno, ou clip sur une chanson complète) | chansons jointes ou paroles chantées dans le brief | **même process que les dernières chansons** : références seules par défaut (persos, décors, objets très complets), clips **muets en Happy Wan**, chanson posée au montage ; annexe E. Un perso qui parle ou chante sur la chanson : ce plan en Muse (E8) |
| **Persos stylisés qui parlent** (hors drama) | persos 3D, cartoon, pâte à modeler… qui disent une réplique | répliques en Muse, voix validée en @Audio (étape 2 ter) ; plans muets en Happy Wan ; annexe C |
| **Drama FR** | des personnages se parlent, ni voix off ni chanson | annexe D, après la confirmation de 1a |
| **Réaliste / UGC** | un humain réaliste parle à l'écran, souvent avec des b-rolls | annexe F ; répliques en Muse, b-rolls en Happy Wan |

Formats de découpage :

| Mode | Reconnaître | Clips |
|---|---|---|
| **Pub hooks + body** (le cas courant : petits ouvriers, marionnette, papier découpé…) | brief avec hooks (souvent 3 à 5 chansons Suno ou VO, une par hook) + un body commun | un clip court par plan (4-6 s) |
| **Clip sur chanson complète** (2-4 min, ex. sœur du Brésil) | une seule chanson longue à illustrer de bout en bout | un clip par plan, durée selon ce qui s'y passe (annexe E6) |

Puis le **type d'audio** : A. chanson (posée au montage, clips muets Happy Wan) · B. voix off (**Flora uniquement**, posée au montage, clips muets Happy Wan) · C. persos qui parlent (clips Muse, voix validée en @Audio, étape 2 ter ; annexes C, D, F) · **B + C, vidéo mixte** : voix off et moments parlés dans la même vidéo.

**Vidéo mixte : une seule voix, définie au début.** Quand le narrateur de la voix off est aussi quelqu'un qu'on voit parler (Anne qui raconte puis parle face caméra, une héroïne qui commente sa journée puis lance une réplique), sa voix est choisie **une fois**, avant tout clip, par les 3 propositions Flora de l'étape 2 ter. Cette même voix sert alors deux fois :
- la **voix off** est générée sur Flora avec ce même modèle et ce même `voice_id` / `voice_name` (mêmes réglages), posée au montage ;
- les **moments parlés à l'écran** sont des clips Muse avec l'extrait validé en @Audio.
- au montage, la voix off est générée d'une traite et chaque réplique s'y insère toute seule : plan listé dans `voice` en mode `insert` (annexe A), la voix off s'arrête le temps de la réplique et reprend après.
Ainsi on reconnaît la même personne d'un bout à l'autre, et chaque plan prend le moteur qui lui va. **Plus de « double vidéo »** : avant, on tournait une vidéo de la personne qui parle en arrière-plan **plus** des b-rolls par-dessus. Désormais, le texte qui n'a pas besoin de la bouche à l'image passe en voix off sur des plans muets Happy Wan ; seuls les moments où voir la personne parler compte (accroche, émotion, témoignage face caméra) sont des clips Muse. Le découpage voix off / parlé à l'écran est proposé dans le plan de prod (1c), phrase par phrase.

**Voix off : Flora uniquement, jamais le connecteur ElevenLabs.** Génération par `flora_create_generations` avec un modèle audio de Flora (`flora_list_models`, type `audio` ; vus le 20/12 : Eleven v4 `t2a-elevenlabs-v4-t2a`, ElevenLabs v3 `t2a-elevenlabs-tts-v3`, Multilingual v2 `t2a-elevenlabs-tts`, Gemini 3.1 Flash TTS `t2a-gemini-3-1-flash-tts` avec `language_code: fr-FR`). **La voix est choisie pour le concept** : qui raconte (âge, sexe), sur quel ton (confidence, récit, expert, énergie), pour quelle cible. « Ingrid » `FFXYdAYPzn8Tw8KiHZqg` n'est plus la voix par défaut : elle reste la voix validée d'Anne et d'une narratrice d'une cinquantaine d'années. La voix choisie est annoncée dans le plan de prod et générée sans attendre de validation ; quand elle n'a jamais servi, la première phrase est envoyée à Victor **en fichier joint** pendant que le reste se génère (Claude ne peut pas écouter ; Victor ne peut pas lire les liens Flora), et une voix validée est notée en étape 8 (concept → voix). Un `voice_id` inconnu de Flora est refusé : reprendre une voix validée ou une voix Gemini en `fr-FR`. Toujours ×1,15 à ×1,17, blancs coupés, français de France sans accent.

**Un seul état du perso par clip** (avant / pendant / après), avec une tenue différente par état et ses propres références. Mettre l'état « avant » et l'état « après » dans le même clip fait revenir le modèle au premier état (sœur du Brésil, S6).

### 1c. Le plan de prod (validé d'un mot avant la première image)

Envoyer en 12 lignes max :
- type + mode + type d'audio ;
- **frame de départ ou références seules** : mon avis, concept par concept (ou par groupe de plans), avec la raison en une ligne. Repères : références seules quand le moteur peut composer librement (ambiance, plans larges, mouvement, chanson) ; frame de départ quand le cadre exact compte (rime visuelle, flacon en gros plan, texte à l'écran, même place dans un même décor, révélation). **Victor donne toujours son avis sur ce point avant qu'on lance** : ne pas partir sans sa réponse ;
- **voix** : quels persos parlent, combien de propositions à faire (3 par perso, sauf voix déjà validée), et pour une chanson les éventuels plans où un perso parle ou chante (annexe E8) ; en vidéo mixte, quelles phrases passent en voix off et lesquelles sont dites à l'écran ;
- **moteur par plan** : combien de plans Muse (parlés) et combien de plans Happy Wan (muets) ;
- nombre de hooks, de plans body (ou de segments) et de clips, et de frames s'il y en a ;
- coût estimé, moteur par moteur : secondes Muse × tarif du jour (1 crédit/s en promo, 2,75 annoncé ensuite) + secondes Happy Wan × 2 crédits/s, en crédits et en euros (≈ 0,05 €/crédit) ;
- les 2-3 points à risque du concept (flacon dans le style, symptôme lisible sans le son, état du perso, texte à l'écran) et comment on les traite ;
- ce que Victor recevra à la fin (previews, zip, noms) ; si les 4 langues sont demandées : voix prévues par langue (annexe G2), qui fournit les textes traduits, coût des langues en €.

Victor valide d'un mot ; s'il ne répond pas et qu'il a dit d'avancer, partir sur ce plan, **sauf le choix frame / références, qui attend toujours son avis**.

### Le test qui compte (tous formats)

Un spectateur qui scrolle **sans le son** doit comprendre de quel problème on parle. Si la réponse est « il a mal quelque part », le plan est à refaire. Chercher le **geste univoque** que seul ce problème provoque et un **objet marqueur** posé à côté. Jamais d'anatomie interne réaliste ; une métaphore habitée (atelier dans la jambe, gouttes à cornes) reste lisible d'un coup d'œil.

**La rime** : le plan du problème et le plan de la reprise ont le même cadre, le même axe et la même lumière ; seule l'action change. Les deux plans partent alors d'une frame de départ, la seconde générée en éditant la première.

## ÉTAPE 2 — Flacon, casting, décors et voix (un seul lot, 10-15 min)

Avec Muse comme avec Happy Wan, les **références font tout** : plus elles sont complètes, moins le modèle invente. Ce sont **les mêmes références** pour les deux moteurs : un perso doit rester identique entre ses plans Muse et ses plans Happy Wan. Chaque perso, chaque lieu qui revient et chaque objet qui compte a ses références avant le premier clip.

1. **Le flacon d'abord**, dans le style du concept (redessiné une fois depuis la photo : forme Boston ronde, bouchon strié, poire noire, **étiquette complète lisible**). Réutiliser la bibliothèque si le style existe déjà. N&B si le concept est N&B. Montré seul, validé avant toute frame ou tout clip produit.
2. En parallèle, `nano_banana_2` 2k, dans le projet Higgsfield :
   - une **character sheet** par perso (vues corps entier + expressions), sans label ni texte, plus son **rendu solo** (point 5) ;
   - chaque **état** d'un perso qui change sur sa propre planche, mêmes hauteurs ;
   - par lieu qui revient : les **vues vides** (annexe D2 point 1), qui servent de références décor ;
   - les objets qui comptent (téléphone, tasse, page produit) en image seule, à leur taille réelle.
3. Règles casting : femme de 52 ans et plus qui fait son âge, gonflée mais jamais enceinte ni obèse, casting blanc français, jamais un perso d'une autre prod, style de la source copié vraiment (planche contact de la source en référence).
4. **Nouveau style seulement** (sinon reprendre le style de la source) : une mini-bible figée en 5 lignes. Rendu (une phrase qui nomme le médium), proportions en hauteurs de tête, lumière en deux régimes qui portent l'arc (ex. doré rasant pour la vie d'avant, bleu plat pour la gêne), palette de 5 hex avec leur usage, et une phrase de *director's note* sur ce que le film raconte vraiment (SUNDAY : « le sujet n'est pas la douleur, c'est le manque »).
5. Rendu solo d'un perso : lignes `Subject / Face / Eyes / Eyebrows / Skin / Hair / Silhouette / Wardrobe / Lighting / Colour`, puis `Pose: neutral reference stance, front-facing, hands empty` + `Camera: 50mm straight on, full body with feet in frame` + `Background: flat neutral grey studio backdrop`. Reference Element créé depuis ce rendu solo, jamais depuis une planche multi-vues. Un element par lieu pour les décors qui reviennent.

### 2 bis. Trois options par personnage, puis la planche complète (ajouté le 26/11/2026)

Demandé par Victor, sur le modèle de Short Drama Studio. Vaut pour **tous les types** du skill.

1. **Pour chaque nouveau perso principal** (celui qui parle ou qui porte l'histoire) : générer **3 options vraiment différentes** (visage, coiffure, tenue), chacune en rendu solo au format du point 5 (corps entier, fond gris neutre, pas de texte), dans le style du concept. Les trois respectent les règles casting du point 3.
2. **Tous les persos dans un seul envoi** : une planche Pillow par perso, les 3 options côte à côte numérotées 1-2-3 (numéros ajoutés au Pillow, jamais générés dans l'image). Une seule question pour tout le casting ; Victor répond d'une ligne (« Claire 2, Marc 1 »). Il peut mélanger (« le visage de la 1 avec la tenue de la 3 ») : refaire alors ce seul perso par édition.
3. **Seulement après son choix** : la character sheet complète du perso retenu (vues corps entier + expressions), faite avec l'option choisie en référence, puis ses états (avant, après) par retouche de cette même image, donc le même visage. Le Reference Element part du rendu solo choisi (point 5).
4. **Pendant qu'il choisit**, ne pas attendre les bras croisés : flacon, vues de lieux, fiches de plans et propositions de voix avancent. Seuls les clips et frames avec un perso attendent son choix.
5. **Pas d'options, une seule proposition** : perso imposé par une source ou une vidéo à adapter, personne réelle (Anne), perso qui revient d'une prod ou d'un épisode précédent, figurants et seconds rôles muets, ou quand Victor dit « choisis toi-même ».

Une fois le casting choisi, enchaîner sans attendre : si Victor corrige un perso, on ne refait que les clips où il apparaît.

### 2 ter. Voix des persos : trois propositions, une voix validée, la même partout (ajouté le 20/12/2026)

Vaut pour **tout perso qui parle à l'écran**, dans tous les types : persos stylisés, drama, réaliste / UGC, et les persos qui parlent dans une pub voix off ou sur chanson. Vaut aussi pour le **narrateur d'une voix off** quand le concept demande une voix de perso (et toujours en vidéo mixte, 1b) : la voix validée sert à la fois à générer la voix off sur Flora et d'@Audio dans les clips Muse. C'est ce qui garantit que la voix ne varie plus d'un clip à l'autre (le défaut d'Omni).

1. **Trois propositions par perso**, vraiment différentes, choisies pour **ce perso et ce concept** : âge, corpulence, caractère, milieu, ton de la scène. Voix **naturelles, dynamiques, émotionnelles**, propres à chaque perso : jamais une « voix de pub », jamais trop jeune pour un perso mûr.
   - Sources, toutes sur Flora : ElevenLabs v3 `t2a-elevenlabs-tts-v3` (indications de jeu entre crochets, ex. `[laughs]`, `[whispers]` : vérifier au premier usage qu'elles sont jouées et non lues), Eleven v4 `t2a-elevenlabs-v4-t2a` (`voice_id` + `stability` ≈ 0,35-0,45 pour plus d'expressivité), Gemini 3.1 Flash TTS `t2a-gemini-3-1-flash-tts` en `fr-FR` (voix F : Gacrux, Sulafat, Kore, Aoede, Leda… ; M : Charon, Algieba, Iapetus, Orus…), et les voix déjà validées de la bibliothèque.
   - Pour décrire le perso à soi-même avant de choisir : « une personne, pas une voix » (annexe D1).
2. **L'extrait : 12 à 15 s, joué, pas lu.** Muse copie ce qu'on lui donne : un extrait plat donne des clips plats. Une réplique écrite pour le perso, dans sa façon de parler, qui passe par **deux ou trois émotions** (confidence, surprise, petit rire, agacement), avec hésitations et respirations. **Jamais une réplique de la pub** (le perso risquerait de la répéter telle quelle). La même réplique pour les trois propositions, pour comparer.
3. **Envoi à Victor en fichiers joints** (`SendUserFile`), numérotés `1_Prenom-voix`, `2_…`, `3_…` : il ne peut pas écouter les liens Flora. Télécharger depuis `media.flora.ai` (autorisé dans l'environnement le 20/12). Claude ne peut pas écouter : il vérifie les mots par transcription et dit que le timbre se juge à l'oreille.
4. **Une fois la voix validée** : `media_import_url` de l'URL Flora → `media_id` Higgsfield. Le noter dans `learnings.md` (concept → perso → voix, modèle, `voice_id` ou `voice_name`, run Flora, `media_id`).
5. **Dans chaque clip où le perso parle** : `audio_references` = son extrait (le même `media_id` partout), et dans le prompt `[PERSO] (@ImageN), in the voice from @AudioN (same timbre, age and warmth)`. L'ordre des @Audio est fixé une fois pour la prod. 5 voix au plus par clip.
6. **Contrôle** : transcription des mots de chaque clip parlé, hauteur de voix comparée entre les clips d'un même perso (`librosa.yin`) ; un clip qui s'écarte est refait. Le timbre et l'accent se jugent à l'oreille, par Victor : le dire.
7. Pendant que Victor écoute, casting, décors et fiches de plans avancent ; seuls les clips parlés attendent sa voix.

## ÉTAPE 3 — Fiches de plans, et frames quand elles sont retenues

1. **Découpage** : chaque phrase du brief = au moins un plan. Plans de 1 à 6 s au montage (clips de 4 s minimum, recoupés). Hooks : 2-3 plans chacun, visuellement différents d'un hook à l'autre (décor, lumière, échelle : deux hooks au même décor = refusé).
2. **Fiche par plan** (tableau interne) : id (`H1a`, `V02b`…), phrase, perso + **état**, décor et vue, cadrage, mouvement de caméra, qui parle et avec quelle voix, **moteur** (Muse si quelqu'un parle à l'image, sinon Happy Wan), références à passer (@Image / @Audio), ancre audio (premiers mots qui ouvrent le plan), **frame de départ oui / non** (décision de 1c). En Happy Wan, frame de départ = **aucune autre référence** : la frame porte tout.
3. **Références seules** : la fiche suffit ; aller directement à l'étape 4.
4. **Frames de départ retenues** : les lancer **toutes** avec `generate_image_batch` (lots de 12, `folder_id` du projet). Pendant que ça tourne : `jobs_wait` par groupe ; dès qu'un groupe est terminé, planche contact + QA de ce groupe, puis `show_generation_by_ids` du groupe. Ne pas attendre le dernier lot pour montrer le premier.
5. Règles de prompt image qui ont évité les rondes :
   - composition **verticale** décrite (haut / milieu / bas) ; jamais « split screen », « grille », « panneaux » sauf mosaïque voulue ;
   - décrire ce qu'on veut, ne pas nommer ce qu'on ne veut pas ;
   - un symptôme **se lit sans le son** : cellulite = peau capitonnée sur jambes nues (elle soulève l'ourlet, ou miroir) ; marques de chaussettes = chaussettes baissées, sillons ; ventre = ballon sous le tablier ;
   - orientation : tête, buste, genoux et pieds dans le même sens ; de profil si doute ;
   - mains : `exactly two arms, two hands` et une action par main ;
   - texte dans l'image : seulement les pancartes du brief, entre guillemets ; aucune onomatopée (BOING, POOF, CLICK…), aucun mot anglais ;
   - flacon : partir du flacon validé, étiquette face caméra, ombre de contact, à l'échelle d'une main, vraiment intégré (lumière, mains) ;
   - rimes visuelles : la seconde frame **en éditant la première**.
6. **Auto-QA avant de montrer** : concept lisible, état du perso, anatomie, orientation, flacon + étiquette, texte parasite, bord de pellicule, doublon de cadrage entre plans voisins. Refaire les défauts **avant** d'envoyer.
7. Livrer **deux planches étiquetées** : `HOOKS` (une ligne par hook) et `BODY` (une ligne par verse), id + durée sur chaque ligne. Une seule validation.

## ÉTAPE 4 — Clips : Muse pour les plans parlés, Happy Wan pour les plans muets

- **Plans parlés → Muse** : `model: muse_video_2_0`, `mode: generate`, `aspect_ratio: 9:16`, `folder_id` du projet. Références en `image_references` (frame de départ éventuelle en premier, puis persos, décor, flacon, objets), voix en `audio_references`.
- **Plans muets → Happy Wan** : `model: happy_wan`, `mode: generate`, `resolution: 720p`, `aspect_ratio: 9:16`, `generate_audio: false`, `folder_id` du projet. Références seules : `image_references` (persos, décor, flacon, objets ; mêmes images que pour Muse). Frame de départ : `start_image` **seule**, sans aucune référence (le modèle refuse le mélange).
- `duration` = durée du plan (version la plus longue) + 1 s, **minimum 4 s en Muse, 3 s en Happy Wan** (plan muet court : on paie à la seconde). Le script remet au format.
- **Un plan par clip** (`one single continuous shot, no cuts`), sauf les clips longs d'ambiance (annexe E6).
- Prompt type (en anglais, répliques en français entre guillemets) :

```
[ASSET ROLES]
@Image1 [is the opening frame: the video opens exactly on it | defines PERSO: preserve face, hair, body proportions and clothing exactly].
@Image2 defines the product bottle: preserve its label, shape and colours exactly; at its real size, it fits in one hand.
@Image3 defines the [lieu]: preserve its layout, objects and lighting.
[STYLE] (une phrase qui nomme le médium, ex. 3D animated feature film, Pixar quality). Vertical 9:16.
[SHOT] One single continuous shot, no cuts. [cadrage]. [mouvement de caméra nommé]. Constant movement from the first to the last frame, never still. Action: [un geste, décrit du début à la fin].
[DIALOGUE] (seulement si quelqu'un parle) PERSO, in the voice from @Audio1, says in natural French from France, [intention, jeu], exactly once: "…"
[SOUND] Only [la voix de PERSO / ambiance du lieu + un bruitage nommé]. No music. No subtitles, no on-screen text, no captions.
```
  - **Plans muets (Happy Wan)** : même prompt sans bloc [DIALOGUE] et sans @Audio ; avec frame de départ, [ASSET ROLES] se réduit à `The video starts on the provided first frame; keep its characters, bottle and set exactly.` Bloc son : `[SOUND] No speech, no voice, no music.` Le son du clip ne sert de toute façon pas au montage (piste remplacée par la chanson ou la voix off).
  - **Même perso sur les deux moteurs** : recopier mot pour mot [ASSET ROLES] et [STYLE] entre ses clips Muse et ses clips Happy Wan, avec les mêmes images en référence, et comparer les bandes d'images à l'étape 5.
  - **mouvement continu jusqu'à la dernière image** : sans ça, une partie des clips se fige à la fin (constaté avec Kling ; à surveiller avec Muse) ;
  - un élément porteur de texte (badge, pancarte, page) ne tourne jamais : « pulses, does not rotate » ;
  - écrans / pages : « text never changes, never morphs, no scrolling » ;
  - toujours dire ce que chaque @ImageN et @AudioN apporte.
- Lancer **les clips des hooks dès que leurs références (et frames) sont validées**, les plans Happy Wan d'abord (les plus lents). Lots de 12 (`generate_video_batch`), ids et moteur notés dans `jobs.tsv`.
- Plans à risque (texte, flacon en gros plan, révélation, concept clé du hook) : deux requêtes, garder la meilleure. Moins cher qu'une ronde.

### Pendant la file vidéo (quelques minutes par clip, avec des retardataires)

- Remplir `prod.json`, vérifier `montage.py prod.json timeline V` sur chaque version, générer les sous-titres.
- Télécharger chaque clip **dès qu'il sort** (`curl` en parallèle) dans `clips/{id}.mp4` et lancer `montage.py prod.json qa` : un clip figé est signalé à Victor immédiatement, pas à la fin.

## ÉTAPE 5 — QA des clips (avant toute preview)

1. `python3 montage.py prod.json qa` : clips manquants, quasi figés (mouvement moyen < 1, faux positif possible sur une scène sombre), queues figées. Le montage n'utilise que la partie animée et ralentit au plus à 0,75×.
2. Bande de 5-6 images par clip (`ffmpeg -vf fps=…,tile=6x1`), lue en entier : perso qui change d'état, membres en trop, texte qui se déforme ou passe en miroir, flacon qui change, décor qui change d'un plan à l'autre du même lieu, image parasite d'une fraction de seconde.
3. Clips parlés : mots transcrits, dits une seule fois ; voix comparée aux autres clips du perso (étape 2 ter, point 6).
4. Relancer seulement le clip fautif (le passage, pas toute la vidéo), consigne corrigée, et le dire à Victor en une ligne. En références seules, si le décor ou un perso dérive malgré deux relances : proposer de passer ce plan en frame de départ (plan muet : ou en MAGI-2).
5. **Même perso, deux moteurs** : comparer la bande d'un plan Happy Wan à celle d'un plan Muse du même perso (visage, coiffure, tenue, proportions). Un écart se refait comme un défaut.

## ÉTAPE 6 — Previews (rapides, 360p)

- **Hooks à la suite** : `montage.py prod.json hooks PREVIEW_HOOKS.mp4` (~45 s de calcul pour 5 hooks).
- **Une version complète** : `montage.py prod.json build 1 PREVIEW_COMPLET.mp4 --subs`.
- Envoyées dans le chat. Victor valide hooks et body en une fois.

## ÉTAPE 7 — Montage final et livraison

- Découpe : chaque version est coupée sur **ses** temps (ancres alignées mot à mot sur la transcription de sa piste). Jamais la timeline d'une autre version.
- **Son des clips** : `montage.py` garde la piste de la version (chanson ou voix off) et coupe le son des clips, **sauf les plans listés dans `voice`** (annexe A) : là, la réplique du clip est gardée, à vitesse normale, calée à l'image près. Deux modes : `duck` (la chanson continue, baissée pendant la réplique, puis remonte en douceur ; défaut sur chanson) et `insert` (la voix off s'arrête le temps de la réplique et reprend juste après ; défaut sur voix off, c'est le cas des vidéos mixtes). Le texte de la réplique, s'il est donné, est sous-titré ; les paroles de la piste ne s'affichent pas pendant une réplique. Le script prévient si une réplique est coupée (`duck` sur un plan trop court : passer en `insert` ou rallonger le plan) ou si la dernière image d'un clip est tenue. Testé le 20/12 sur un montage d'essai : réplique calée à 0 image près, rendu sans `voice` identique à l'ancien. À vérifier à l'oreille sur la première vraie prod : niveau de la voix (`voice_gain`) et de la chanson baissée (`duck`).
- Transitions : **coupes franches par défaut**. Quelques transitions adaptées au plan, seulement là où elles servent le dynamisme (changement de monde ou de lieu, révélation produit, plan final), pas trop : clé `trans` de `prod.json` (`{"V07a": "fadeblack"}`, noms `xfade` de ffmpeg, 0,26 s). **Plus d'iris rond** (retour de Victor : c'était pour un concept précis) ; la clé `iris` ne sert que s'il le redemande.
- Grain / tremblement de pellicule léger sur les concepts vintage (`film_weave: true`).
- Sous-titres (seulement quand Victor les demande ; sinon aucun texte incrusté) : texte du brief **mot pour mot**, calés mot à mot sur la piste de chaque version ; blanc contour noir ; cartouche du hook blanc sur fond noir en haut pendant le hook. **Cible 55 ans et plus → `"subs_xl": true`** (sous-titres 70 px et cartouche 58 px en 720p, blocs de 3 mots : validé par Victor le 16/11).
- Rendu et zip en une commande, lancée **dès la validation**, en arrière-plan :
  `python3 montage.py prod.json deliver "LYNAE_…_MO-VICTOR_CW-RAPHAEL"` (le titre exact collé par Victor).
  → `HOOK_{n}_{TITRE}.mp4` dans un dossier au nom du titre, zippé sans compression. **720p natif, jamais d'upscale.** ~2 min par version de 2 min 40 sur 2 cœurs (5 versions + zip : 11 min, 350 Mio, testé le 16/11).
- **Qualité (option A, choisie par Victor le 16/11)** : un seul zip, toujours ≤ 400 Mio. Le script calcule le débit maximum selon la durée totale des versions (CRF 22, plafond ≤ 3,9 Mb/s). Différence avec un rendu à 5,6 Mb/s invisible à l'œil (similarité 98,7 %). Si le zip dépasse quand même (versions très longues), le script le signale : envoyer en deux zips plutôt que baisser encore la qualité.
- Toute incrustation (sous-titres, transitions) réencode forcément les clips Higgsfield. Pour les livraisons **sans** texte incrusté, livrer les clips Higgsfield d'origine, sans réencodage.
- Le pont vers son PC est limité à 30 Mo par fichier : inutile pour les vidéos.
- **Archive des sources, à chaque livraison (même en FR seul)** : dans le dossier de sortie qui survit au conteneur (`/mnt/user-data/outputs` s'il existe, sinon le dossier de travail versionné), un dossier `SOURCES_{TITRE}/` avec `prod.json`, `jobs.tsv` (id de chaque clip Higgsfield → plan, moteur), les pistes audio (chansons, voix off, extraits de voix validés), les `words_*.json`, les sous-titres, et une ligne par perso parlant (voix Flora, `media_id`). Quelques Mo : les clips se retéléchargent depuis Higgsfield par leur id. Une traduction faite des mois plus tard (winner) repart de là sans rien reconstruire.

## ÉTAPE 8 — Retour

Consigner dans `references/learnings.md` : ce que Victor a fait refaire et pourquoi (une ligne par cause, avec la règle qui l'évite), chaque nouveau flacon stylisé validé (style → job id), **chaque voix validée** (concept → perso → voix, `media_id`), et ce qui se confirme ou tombe sur Muse et Happy Wan (frame de départ ou références, durées, défauts, perso identique ou non entre les deux moteurs).

## ÉTAPE 9 — Les 4 langues (décidées en 1a)

- **4 langues demandées en 1a** : dès que Victor valide la version FR, lancer l'annexe G sans autre question. Tout ce qui pouvait l'être a été préparé pendant la prod FR (G1). Livrer les zips des langues au fur et à mesure.
- **FR seulement** : ne rien lancer. Rappeler en une ligne, avec la livraison, que la vidéo peut être traduite plus tard (skill `traduction`, qui repartira de l'archive `SOURCES_{TITRE}/`).

## Pièges connus

- **Flacon** : générique, sans étiquette, trop grand, posé de travers, pipette striée ou trop longue. Toujours partir du flacon validé.
- **Image flash aux coupes** : durées arrondies à la seconde ou clip plus court que le plan. Le script coupe à l'image près.
- **Muse en panne / file bloquée** : prévenir Victor et attendre ; les plans parlés ne passent pas sur un autre moteur. **Happy Wan en panne ou qui rate un plan deux fois** : proposer MAGI-2 pour ce plan, en le disant.
- **Prix** : la promo Muse (1 crédit/s) est annoncée jusqu'au 22/12. Après, refaire un `estimate_video_cost` (Muse et Happy Wan) et corriger les prix de ce skill.
- **Filtre de contenu** : silhouette féminine + créature dans le même plan, gros plans de ventre/cuisses, « cellulite » écrit. Reformuler (« dimpled orange-peel skin texture »), recadrer, ou séparer en deux plans ; on réécrit le plan jusqu'à ce qu'il passe.
- **Presets Higgsfield** proposés à la place du prompt (« IN THE DARK » `24bae836-2c4a-48e0-89b6-49fcc0b21612`) : refuser avec `declined_preset_id`.
- **Upload** : `media_upload` → `curl PUT` → `media_confirm`. Préférer les job ids des images (aucun upload) et `media_import_url` pour les audios Flora.
- **faster-whisper** : audio en tableau float32 16 kHz (le chemin fichier plante avec av) ; `small` suffit, `medium` (2,5× plus lent) seulement si les ancres échouent.
- **Le miroir** : le modèle image retourne la scène d'un plan à l'autre ; vérifier l'orientation entre les deux plans d'une rime.
- **La lévitation** : perso qui se lève ou s'assoit sans appui ; ajouter `one foot stays planted on the floor`.
- **Le doublon** : deux plans voisins au même cadrage vident le rythme ; varier échelle et axe.
- **Lynaé** : dans tout texte parlé, écrire « Lynaé », jamais « Lynae » ; dans le prompt : `The brand name Lynaé is pronounced "li-na-É".`
- **Rôles de références** : toujours dire ce que chaque @ImageN et @AudioN apporte.
- **Modération** : tout objet qui descend et presse sur une coupe anatomique (Venalys) est bloqué. Faire porter le problème par le geste et un objet du quotidien.
- **Planche storyboard générée** : le modèle passe en dessin 2D et les `<<<id>>>` fuient en clair (`<IMAGE 0>`). Toujours de vraies frames 9:16, assemblées en planche au Pillow.
- **Voix qui ne colle pas au perso** (trop jeune, trop lisse, « voix de pub ») : refaire des propositions (étape 2 ter) avec un extrait plus joué, plutôt que corriger par le prompt.
- **Sorties d'outils longues** : elles remplissent la conversation et forcent un compactage qui coûte plusieurs minutes. Scripts silencieux, planches en fichier, jamais de JSON complet affiché.

## Annexe A — `prod.json`

```json
{
 "fps": 24, "clips": "clips", "film_weave": true, "subs_xl": true,
 "versions": {
  "1": {"audio": "/mnt/user-data/uploads/…Hook1_1.mpga",
        "hook": [["H1a", "il y a une raison"], ["H1b", "et ça peut vite"]],
        "hook_text": "Texte du hook 1, mot pour mot.",
        "caption": "CARTOUCHE DU HOOK 1"}
 },
 "body": [["V02a", "quelle est la meilleure"], ["V02b", "le régime non"], ["V11de", "@END:offre"]],
 "trans": {"V03a": "fadeblack", "V11de": "smoothup"}, "head": {"V05": 0.2},
 "fit": ["V09ab"], "speed": {"V02b": 2.0},
 "body_text": "Texte du body, mot pour mot, une phrase par ligne."
}
```
- Ancre = les 2-4 premiers mots **chantés** qui ouvrent le plan (nombres en lettres). `@END:mot` = le plan commence à la fin de ce mot.
- `voice` : plans où un perso parle à l'écran dans une vidéo sur chanson ou voix off : `{"V05": {"mode": "insert", "text": "Moi, j'ai essayé…"}}` (ou `{"V05": "duck"}`). `duck` : la piste continue, baissée à `duck` (0,22 par défaut) pendant le plan ; l'ancre du plan est le mot chanté où la réplique commence. `insert` : la piste est coupée à l'ancre du plan (souvent `@END:mot`) le temps de la réplique (fin de parole détectée dans le clip), puis reprend ; tout ce qui suit est décalé d'autant, sous-titres compris. `voice_gain` (1,0) : volume des répliques. Un plan `voice` n'est jamais accéléré ni ralenti. Vidéo 100 % parlée (drama, UGC) : pas de `montage.py`, montage bout à bout des clips (annexes D, F).
- `fit` : clips gardés en entier (révélation), retimés sur la durée du plan. `speed` : clips d'impact accélérés.
- `trans` : transition `xfade` à l'entrée du plan nommé (coupe franche partout ailleurs). `head` : secondes coupées au début d'un clip dont les premières images sont parasites (un nombre pour tous les clips, ou par id). `film_weave` : `true` seulement pour un concept vintage.
- Clips nommés `clips/{id}.mp4`. Clip absent = carton gris dans la preview.
- Dépendances : `pip install --break-system-packages faster-whisper soundfile`, police Poppins installée.

## Annexe B — `montage.py` (copier tel quel dans le dossier de prod)

```python
#!/usr/bin/env python3
"""Montage oneshot : transcription, découpe sur les paroles/VO, QA mouvement, preview, rendu final.
Usage :
  python3 montage.py prod.json transcribe            # mots horodatés de chaque version (faster-whisper)
  python3 montage.py prod.json timeline V            # affiche la découpe de la version V
  python3 montage.py prod.json qa                    # plans figés / clips manquants
  python3 montage.py prod.json hooks OUT.mp4         # preview des hooks à la suite (sans sous-titres)
  python3 montage.py prod.json build V OUT.mp4 [--subs] [--final]
  python3 montage.py prod.json deliver TITRE         # rendu final de toutes les versions + zip ≤ 380 Mio
prod.json : voir le SKILL.md (versions, shots, trans, head, captions, textes, subs_xl, voice)."""
import json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
import numpy as np

P = json.load(open(sys.argv[1])); ROOT = os.path.dirname(os.path.abspath(sys.argv[1]))
FPS = P.get("fps", 24); T = P.get("iris_len", 0.26); H = T / 2
CLIPS = os.path.join(ROOT, P.get("clips", "clips")); TMP = os.path.join(ROOT, "tmp_m"); os.makedirs(TMP, exist_ok=True)
NUM = P.get("numbers", {"60": "soixante", "61": "soixante et un", "75": "soixante-quinze", "20": "vingt",
       "13": "treize", "3": "trois", "65": "soixante-cinq", "10000": "dix mille"})

def sh(cmd): subprocess.check_call(cmd)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def norm(w):
    w = w.lower().strip().replace("’", "'")
    w = NUM.get(re.sub(r"[^\w]", "", w), w)
    return re.sub(r"[^\w' -]", "", w)
def song(v): return P["versions"][str(v)]["audio"]

# Plans où le perso parle à l'écran (clé "voice") : on garde le son du clip, à vitesse normale.
#   "duck"   : la chanson / voix off continue, baissée pendant la réplique (chanson : défaut)
#   "insert" : la piste s'arrête le temps de la réplique et reprend après (voix off : défaut)
VOICE = {k: (dict(v) if isinstance(v, dict) else {"mode": v}) for k, v in P.get("voice", {}).items()}
DUCK = P.get("duck", 0.22); VGAIN = P.get("voice_gain", 1.0); FADE = 0.25
def head_of(n): return HEAD.get(n, 0) if isinstance(HEAD, dict) else HEAD
def speech_end(n):
    """Fin de la parole dans le clip (secondes après le début utile), d'après silencedetect."""
    c = f"{CLIPS}/{n}.mp4"; h = head_of(n); L = dur(c) - h
    r = subprocess.run(["ffmpeg","-v","info","-ss",f"{h:.3f}","-i",c,"-vn","-af","silencedetect=n=-35dB:d=0.3","-f","null","-"],capture_output=True,text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    if st and (len(st) > len(en) or en[-1] >= L - 0.1): return min(L, st[-1] + 0.35)   # silence jusqu'à la fin : la parole s'arrête là
    return L

def transcribe():
    import soundfile as sf
    from faster_whisper import WhisperModel
    m = WhisperModel(P.get("whisper", "small"), device="cpu", compute_type="int8", cpu_threads=os.cpu_count())
    for v in P["versions"]:
        wav = f"{TMP}/a{v}.wav"; sh(["ffmpeg","-v","error","-y","-i",song(v),"-vn","-ac","1","-ar","16000",wav])
        a, _ = sf.read(wav, dtype="float32")   # passer un tableau : faster-whisper/av plante sur le fichier
        segs, _ = m.transcribe(a, language=P.get("lang", "fr"), word_timestamps=True, beam_size=1)   # ~30 s par chanson de 2 min 40
        out = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in segs for w in s.words]
        json.dump(out, open(f"{ROOT}/words_{v}.json", "w"), ensure_ascii=False); print("ok", v, flush=True)

def words(v):
    m = []
    for s, e, t in json.load(open(f"{ROOT}/words_{v}.json")):
        t = t.strip()
        if m and t[:1] in ("'", "-", "’"): m[-1][1] = e; m[-1][2] += t; continue
        if m and re.fullmatch(r"0{3}[.,?!]?", t) and re.fullmatch(r"\d+", m[-1][2]): m[-1][1] = e; m[-1][2] += "000"; continue
        if t in ("?", "!", ".", ","): continue
        m.append([s, e, t])
    return [(s, e, norm(t)) for s, e, t in m]

def find(W, anchor, i0):
    if anchor.startswith("@END:"):
        tgt = norm(anchor[5:]); best = None
        for i in range(i0, len(W)):
            if SequenceMatcher(None, W[i][2], tgt).ratio() > 0.7: best = i
        best = len(W) - 1 if best is None else best
        return best, W[best][1]
    a = " ".join(norm(t) for t in anchor.split()); best, bi = 0, None
    for i in range(i0, min(len(W), i0 + 80)):
        cand = " ".join(w[2] for w in W[i:i + len(a.split()) + 2])[:len(a)]
        r = SequenceMatcher(None, cand, a).ratio()
        if r > best: best, bi = r, i
    if bi is None or best < 0.55: raise SystemExit(f"ancre introuvable v?: « {anchor} » ({best:.2f}) — corriger l'ancre dans prod.json")
    return bi, W[bi][0]

def timeline(v): return plan(v)[0]
def total(v): return plan(v)[2]
_PLAN = {}
def plan(v):
    """Découpe + insertions : (timeline, [(t_piste, durée, plan)], durée totale)."""
    v = str(v)
    if v in _PLAN: return _PLAN[v]
    tl0 = timeline0(v); sd = dur(song(v)); ins, shift, tl = [], 0.0, []
    for n, s, e in tl0:
        g = 0.0
        if VOICE.get(n, {}).get("mode") == "insert" and os.path.exists(f"{CLIPS}/{n}.mp4"):
            g = speech_end(n); ins.append((s, g, n))
        tl.append((n, s + shift, e + shift + g)); shift += g
    _PLAN[v] = (tl, ins, sd + shift); return _PLAN[v]
def shifted(v, t):
    return t + sum(g for t0, g, _ in plan(v)[1] if t >= t0 - 1e-3)

def timeline0(v):
    W = words(v); sd = dur(song(v))
    shots = P["versions"][str(v)]["hook"] + P["body"]
    out, i = [], 0
    for name, anchor in shots:
        j, t = find(W, anchor, i); i = j + 1; out.append([name, t])
    out[0][1] = 0.0
    if sd - out[-1][1] < 1.6: out[-1][1] = max(out[-2][1] + 1.2, sd - 1.6)
    return [(n, t, out[k + 1][1] if k + 1 < len(out) else sd) for k, (n, t) in enumerate(out)]

MCACHE = f"{ROOT}/motion_cache.json"
MOT = {k: tuple(v) for k, v in json.load(open(MCACHE)).items()} if os.path.exists(MCACHE) else {}
def active_len(clip):   # analyse de mouvement, mise en cache disque (refaite seulement si le clip change)
    key = f"{clip}|{os.path.getmtime(clip):.0f}"
    if key in MOT: MOT[clip] = MOT[key]
    if clip not in MOT:
        raw = subprocess.run(["ffmpeg","-v","error","-i",clip,"-vf","scale=90:160,format=gray","-f","rawvideo","-"],capture_output=True).stdout
        f = np.frombuffer(raw, np.uint8).reshape(-1, 160, 90).astype(np.int16); d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
        k = len(d)
        while k > 12 and d[k - 1] < 0.6: k -= 1
        MOT[clip] = MOT[key] = (max(1.0, (k + 1) / FPS), float(d.mean()))
        json.dump({k: v for k, v in MOT.items() if "|" in k}, open(MCACHE, "w"))
    return MOT[clip]

def qa():
    names = sorted({n for v in P["versions"] for n, _ in P["versions"][v]["hook"]} | {n for n, _ in P["body"]})
    for n in names:
        c = f"{CLIPS}/{n}.mp4"
        if not os.path.exists(c): print(f"{n:8s} MANQUANT"); continue
        A, mean = active_len(c); L = dur(c)
        flag = "  <-- QUASI FIGÉ ? vérifier à l oeil (scène sombre = faux positif)" if mean < 1.0 else ("  <-- se fige à la fin" if L - A > 0.8 else "")
        print(f"{n:8s} {L:4.1f}s actif {A:4.1f}s mouvement {mean:5.2f}{flag}")

FIT = set(P.get("fit", [])); SPEED = P.get("speed", {}); HEAD = P.get("head", 0)
def seg(name, d, outp):
    c = f"{CLIPS}/{name}.mp4"; n = round(d * FPS)
    if not os.path.exists(c):
        src = ["-f","lavfi","-i",f"color=0x202020:s=720x1280:r={FPS}:d={d+1}"]; vf = "null"
    else:
        h = HEAD.get(name, 0) if isinstance(HEAD, dict) else HEAD   # premières images parasites coupées
        L = dur(c) - h; A = active_len(c)[0] - h; src = ["-i", c]
        if name in FIT:
            vf = f"setpts=PTS*{d/L:.4f}" if d / L >= 0.6 else f"trim=start={max(0,L-d-0.05):.3f},setpts=PTS-STARTPTS"
        elif name in VOICE: vf = "null"   # réplique : jamais retimée (le son resterait décalé)
        elif name in SPEED: vf = f"setpts=PTS/{SPEED[name]}"
        elif d > A: vf = f"trim=end={A:.3f},setpts=PTS*{min(d/A, 1/0.75):.4f}"   # on ralentit la partie animée (max 0,75x)
        else: vf = "null"
        if h: vf = f"trim=start={h:.3f},setpts=PTS-STARTPTS," + vf
        vf += ",tpad=stop_mode=clone:stop_duration=3"
    vf += f",fps={FPS},scale=720:1280:flags=lanczos,setsar=1"
    sh(["ffmpeg","-v","error","-y",*src,"-vf",vf,"-frames:v",str(n),"-an","-c:v","libx264","-preset","ultrafast","-crf","10","-pix_fmt","yuv420p",outp])   # intermédiaire quasi sans perte, rapide

def maxrate():
    """Débit plafond pour que toutes les versions tiennent dans un zip de 380 Mio (limite d'envoi 400 Mio)."""
    total = sum(globals()["total"](v) for v in P["versions"])
    return min(3.9e6, 380 * 8 * 1048576 / total - 220e3)

def main_audio(v, tl):
    """Piste de la version : chanson / voix off, avec les insertions et les répliques des clips mélangées."""
    v = str(v); _, ins, tot = plan(v)
    vk = [(k, n, s, e) for k, (n, s, e) in enumerate(tl) if n in VOICE and os.path.exists(f"{CLIPS}/{n}.mp4")]
    if not vk and not ins: return song(v)
    out = f"{TMP}/audio_{v}.wav"; TR = P.get("trans", {}); iris = set(P.get("iris", []))
    fmt = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    fc, cuts, a0 = [], [], 0.0
    for t0, g, _ in ins: cuts.append((a0, t0, g)); a0 = t0
    cuts.append((a0, None, 0))
    parts = []
    for i, (a, b, g) in enumerate(cuts):
        fc.append(f"[0:a]{fmt},atrim=start={a:.3f}" + (f":end={b:.3f}" if b is not None else "") + f",asetpts=PTS-STARTPTS[p{i}]"); parts.append(f"[p{i}]")
        if g: fc.append(f"aevalsrc=0|0:s=48000:d={g:.3f},{fmt}[z{i}]"); parts.append(f"[z{i}]")
    fc.append(f"{''.join(parts)}concat=n={len(parts)}:v=0:a=1[m0]")
    env = "0"
    for k, n, s, e in vk:   # fenêtres de baisse (mode duck), avec rampes douces
        if VOICE[n].get("mode") == "insert": continue   # la piste est déjà coupée pendant la réplique
        a, b = s - FADE, e + FADE
        env = f"max({env},clip((t-{a:.3f})/{FADE},0,1)*clip(({b:.3f}-t)/{FADE},0,1))"
    fc.append(f"[m0]volume='1-{1-DUCK:.3f}*{env}':eval=frame[m]")
    inputs, mix = [], ["[m]"]
    for j, (k, n, s, e) in enumerate(vk):
        nm = tl[k][0]; dd = 0 if k == 0 else (T if nm in TR or nm in iris else 1 / FPS)
        st = max(0.0, s - dd / 2); L = e - st; h = head_of(n); se = speech_end(n)
        if e - s > dur(f"{CLIPS}/{n}.mp4") - h + 0.3: print(f"  NOTE {n} : plan plus long que le clip, dernière image tenue {e-s-dur(f'{CLIPS}/{n}.mp4')+h:.1f}s", flush=True)
        if se > e - s + 0.05: print(f"  ATTENTION {n} : réplique coupée ({se:.1f}s de parole pour {e-s:.1f}s de plan) — passer en insert ou rallonger le plan", flush=True)
        inputs += ["-i", f"{CLIPS}/{n}.mp4"]
        fc.append(f"[{j+1}:a]{fmt},atrim=start={h:.3f}:end={h+L:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={max(0,L-0.08):.3f}:d=0.08,volume={VGAIN},adelay=delays={st*1000:.0f}:all=1[c{j}]")
        mix.append(f"[c{j}]")
    fc.append(f"{''.join(mix)}amix=inputs={len(mix)}:duration=first:normalize=0,atrim=end={tot:.3f}[aout]")
    sh(["ffmpeg","-v","error","-y","-i",song(v),*inputs,"-filter_complex",";".join(fc),"-map","[aout]","-c:a","pcm_s16le",out])
    return out

def build(v, out, names=None, ass=None, final=False, preview=False):
    t0 = time.time(); tl = timeline(v)
    if names: tl = [t for t in tl if t[0] in names]
    end = tl[-1][2]; jobs = []
    for k, (n, s, e) in enumerate(tl):
        a = s - (H if k else 0); b = e + (H if k < len(tl) - 1 else 0)
        jobs.append((n, b - a, f"{TMP}/v{v}_{k:02d}.mp4"))
    for n, _, _ in jobs:
        if os.path.exists(f"{CLIPS}/{n}.mp4"): active_len(f"{CLIPS}/{n}.mp4")
    with ThreadPoolExecutor(os.cpu_count()) as ex: list(ex.map(lambda j: seg(*j), jobs))
    files = [j[2] for j in jobs]
    fc, last = [], "0:v"; iris = set(P.get("iris", [])); TR = P.get("trans", {})
    for k in range(1, len(tl)):
        nm = tl[k][0]; tr, dd = (TR[nm], T) if nm in TR else ("circlecrop", T) if nm in iris else ("fade", 1 / FPS)
        fc.append(f"[{last}][{k}:v]xfade=transition={tr}:duration={dd:.4f}:offset={tl[k][1]-dd/2:.3f}[x{k}]"); last = f"x{k}"
    post = ("crop=w=iw-12:h=ih-20:x='6+2*sin(n*1.9)+1.5*sin(n*0.41)':y='10+2.5*sin(n*1.3)+2*cos(n*0.57)',scale=720:1280:flags=lanczos,"
            "eq=eval=frame:brightness='0.018*sin(n*2.3)+0.01*sin(n*0.7)'") if P.get("film_weave", True) else "null"
    if ass: post += f",ass={ass}"
    if preview: post += ",scale=360:640"
    fc.append(f"[{last}]{post}[vout]" if len(tl) > 1 else f"[0:v]{post}[vout]")
    enc = ["-preset","veryfast","-crf","22","-maxrate",f"{maxrate():.0f}","-bufsize","8M"] if final else ["-preset","ultrafast","-crf","26"]
    aud = main_audio(v, timeline(v))
    sh(["ffmpeg","-v","error","-y",*sum([["-i", f] for f in files], []),"-i",aud,"-filter_complex",";".join(fc),
        "-map","[vout]","-map",f"{len(files)}:a","-t",f"{end:.3f}","-c:v","libx264",*enc,
        "-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-movflags","+faststart",out])
    print(f"v{v} -> {os.path.basename(out)} {time.time()-t0:.0f}s {os.path.getsize(out)/1048576:.0f} Mio", flush=True)

XL = P.get("subs_xl", False)
def subs(v, out):
    W = words(v); txt = P["versions"][str(v)]["hook_text"] + " " + P["body_text"]
    T_ = []
    for t in txt.replace("\n", " ").split():
        if T_ and t in ("?", "!", ":", "%", ";"): T_[-1] += " " + t
        else: T_.append(t)
    a = [norm(t).replace("-", " ") for t in T_]; b = [w[2].replace("-", " ") for w in W]
    sm = SequenceMatcher(None, a, b, autojunk=False); st = [None] * len(T_); en = [None] * len(T_)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("equal", "replace"):
            for k in range(i2 - i1):
                jj = j1 + min(j2 - j1 - 1, int(k * (j2 - j1) / (i2 - i1))); st[i1+k], en[i1+k] = W[jj][0], W[jj][1]
    known = [i for i in range(len(T_)) if st[i] is not None]
    for i in range(len(T_)):
        if st[i] is None:
            p = max([k for k in known if k < i], default=None); q = min([k for k in known if k > i], default=None)
            t0 = en[p] if p is not None else 0; t1 = st[q] if q is not None else t0 + .4; st[i] = t0 + (t1 - t0) * .3; en[i] = t0 + (t1 - t0) * .7
    ch, cur = [], []
    for i, t in enumerate(T_):
        cur.append(i); s_ = " ".join(T_[j] for j in cur)
        pe = re.search(r"[.,?!:…\"]$", t); ne = i + 1 < len(T_) and re.search(r"[.,?!:…\"]$", T_[i + 1])
        mw, mc = (3, 17) if XL else (4, 22)
        if pe or ((len(cur) >= mw or len(s_) >= mc) and not (ne and len(cur) < mw + 1 and len(s_) < mc + 5)): ch.append(cur); cur = []
    if cur: ch.append(cur)
    st = [shifted(v, x) for x in st]; en = [shifted(v, x) for x in en]
    ts = lambda x: f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"; sd = total(v); L = []
    vw = [(n, s, e) for n, s, e in timeline(v) if n in VOICE and os.path.exists(f"{CLIPS}/{n}.mp4")]
    for c, g in enumerate(ch):
        s = st[g[0]]; nx = st[ch[c+1][0]] if c + 1 < len(ch) else sd; e = min(nx, en[g[-1]] + .7)
        if e - s < .35: e = min(nx, s + .35)
        if any(a <= s < b for _, a, b in vw): continue          # pas de paroles de la piste sous une réplique
        for _, a, b in vw:
            if s < a < e: e = a
        L.append(f"Dialogue: 0,{ts(s)},{ts(e)},Sub,,0,0,0,,{' '.join(T_[j] for j in g)}")
    for n, a, b in vw:   # sous-titres de la réplique (texte de "voice" : {"V05": {"text": "…"}})
        tx = VOICE[n].get("text", "").split()
        if not tx: continue
        mw = 3 if XL else 4; blocks = [tx[i:i + mw] for i in range(0, len(tx), mw)]; sp = min(b - a, speech_end(n)); step = sp / len(blocks)
        for i, bl in enumerate(blocks): L.append(f"Dialogue: 0,{ts(a + i*step)},{ts(a + (i+1)*step)},Sub,,0,0,0,,{' '.join(bl)}")
    hook_end = [t for t in timeline(v) if t[0] in dict(P['versions'][str(v)]['hook'])][-1][2]
    if P["versions"][str(v)].get("caption"): L.append(f"Dialogue: 1,{ts(0)},{ts(hook_end)},Cap,,0,0,0,,{P['versions'][str(v)]['caption']}")
    if XL:   # cible 55 ans et plus : validé par Victor le 16/11 (petits ouvriers)
        st_ = "Poppins,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,6,2,2,40,40,300,1"
        cap = "Poppins,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,3,20,0,8,40,40,90,1"
    else:
        st_ = "Poppins,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,1,2,60,60,330,1"
        cap = "Poppins,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,3,14,0,8,60,60,95,1"
    open(out, "w").write("[Script Info]\nScriptType: v4.00+\nPlayResX: 720\nPlayResY: 1280\nWrapStyle: 0\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Sub,{st_}\nStyle: Cap,{cap}\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(L) + "\n")

if __name__ == "__main__":
    cmd = sys.argv[2]
    if cmd == "transcribe": transcribe()
    elif cmd == "timeline":
        for n, s, e in timeline(sys.argv[3]): print(f"{n:8s} {s:7.2f} {e:7.2f} {e-s:5.2f}")
    elif cmd == "qa": qa()
    elif cmd == "hooks":
        parts = []
        for v in P["versions"]:
            o = f"{TMP}/hook{v}.mp4"; build(v, o, names=dict(P["versions"][v]["hook"]), preview=True); parts.append(o)
        open(f"{TMP}/h.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
        sh(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{TMP}/h.txt","-c","copy",sys.argv[3]])
    elif cmd == "build":
        v = sys.argv[3]; ass = None
        if "--subs" in sys.argv: ass = f"{TMP}/subs_{v}.ass"; subs(v, ass)
        build(v, sys.argv[4], ass=ass, final="--final" in sys.argv, preview="--final" not in sys.argv)
    elif cmd == "deliver":
        title = sys.argv[3]; D = f"{ROOT}/{title}"; os.makedirs(D, exist_ok=True)
        for v in P["versions"]:
            ass = f"{TMP}/subs_{v}.ass"; subs(v, ass)
            build(v, f"{D}/HOOK_{v}_{title}.mp4", ass=ass, final=True)
        z = f"{ROOT}/{title}.zip"
        if os.path.exists(z): os.remove(z)
        subprocess.check_call(["zip","-0","-rq",z,title], cwd=ROOT)
        mb = os.path.getsize(z) / 1048576
        print(f"ZIP {z} {mb:.0f} Mio" + ("  <-- DÉPASSE 400 Mio : baisser crf ou envoyer en 2 zips" if mb > 395 else ""))
```

## Annexe C — Persos stylisés qui parlent (hors drama), Muse 2

Voix : étape 2 ter (3 propositions, extrait validé en @Audio sur chaque clip parlé). Frame de départ ou références seules : décision de 1c.

Paramètres : `muse_video_2_0`, `generate`, 9:16, **un clip par réplique** (5 à 7 s ; au-delà de ~20 mots, couper en deux clips). Les plans du même film où personne ne parle (réaction muette, insert, plan d'ambiance) : Happy Wan 720p, mêmes références (étape 4). Références : perso (rendu solo + planche), décor, flacon, voix. Prompt en anglais, répliques en français entre guillemets :

```
[ASSET ROLES]
@Image1 defines [PERSO]; preserve face, hairstyle, body proportions and clothing exactly.
@Image2 defines the product bottle; preserve its label, shape and colours exactly; it fits in one hand.
@Image3 defines the [décor]; preserve its layout and lighting.
@Audio1 is [PERSO]'s voice.
[STYLE] […]. Vertical 9:16. One single continuous shot, no cuts. [mouvement de caméra nommé].
[SHOT] [action physique, un geste]. [jeu : ce que fait le corps avant et pendant la réplique].
[DIALOGUE] [PERSO], in the voice from @Audio1 (same timbre, age and warmth), says in natural spoken French from France, [intention], exactly once, with no repeated words: "…"
[SOUND] Only this line is spoken. Quiet ambience of [lieu]. The brand name Lynaé is pronounced "li-na-É". No background music. No subtitles, no on-screen text, no captions.
```
Toujours le nom du perso avant sa réplique (jamais « he says »), une seule bouche active à la fois, ≈ 2,5 mots/s maximum. Recopier [ASSET ROLES] et [STYLE] à l'identique sur chaque clip du même perso. Voix off dans une vidéo où des persos parlent : la voix off reste Flora, posée au montage, jamais générée par Muse ; si c'est la voix d'un perso, même voix Flora que son @Audio (vidéo mixte, 1b).

## Annexe D — BRANCHE DRAMA : personnages qui parlent, voix françaises, Muse 2

Validée par Victor le 22/11/2026 sur un drama 3D de 22 s à trois persos (Hélène, Marc, Léa ; tourné alors en Omni 1.2, projet `BENCH-DRAMA-PIXAR-OMNI12`), passée en Muse 2 le 20/12/2026. Cette branche ne sert **que** pour ce style : drama, personnages qui se parlent, voix françaises. Elle remplace les étapes 3 à 7 pour le découpage et les clips ; les étapes 0 à 2 ter s'appliquent. Objectif : on ressent l'émotion, les voix sont naturelles et identiques d'un clip à l'autre, et rien n'est incohérent (bon perso qui parle, bon regard, même décor, même place).

### D0. Le déroulé, dans cet ordre

1. **Écriture** : scène, répliques, découpage en moments clés, une fiche par plan (D3) et une fiche par lieu (D5).
2. **Casting** : 3 options par perso principal, Victor choisit, puis une planche par perso (étape 2 et 2 bis du skill), sans texte ni légende. Victor valide.
3. **Voix** : 3 propositions par perso qui parle (étape 2 ter) ; Victor choisit à l'oreille, perso par perso.
4. **Décor** : trois vues vides par lieu (D2). Victor valide une fois.
5. **Frames** (si retenues en 1c) : une par plan, sur les moments clés (D2). Contrôles, puis planche numérotée. Victor valide, sauf s'il a demandé la preview directement. En références seules : la fiche de plan (D3) et les vues vides en @Image suffisent.
6. **Clips** : Muse pour les répliques (D4), Happy Wan 720p pour les plans muets (inserts d'objet, réactions sans parole, plans d'ambiance), mêmes références ; puis contrôles (D3) ; refaire seulement les clips fautifs et le dire.
7. **Livraison** : preview montée bout à bout dans le chat (voix égalisées, coupes sur la parole) + un zip des clips Higgsfield d'origine numérotés dans l'ordre, non recompressés, sans aucun texte incrusté. Dire quel fichier est quoi. Puis les 4 langues si elles ont été demandées en 1a (étape 9).

### D1. Voix : émotionnelles et naturelles, à chaque fois

La voix elle-même vient de l'extrait validé (étape 2 ter) : c'est lui qui la fixe. Le prompt ne décrit plus le timbre, il dirige le **jeu**. Ce qui sonnait IA : les étiquettes techniques (`baritone`, `soprano`, `smooth`, `teasing drawl`, `almost murmured`, `voice acting`). Ce qui sonne humain :

1. **Choisir les propositions comme on choisit une personne, pas une voix** : un·e [âge] ans ordinaire, pas un acteur ni une voix off, avec 2-3 traits concrets, une diction de tous les jours, de petites respirations. La voix colle au physique du perso (âge, corpulence).
2. **Jouer l'émotion par le corps**, dans le bloc SHOT, avant et pendant la réplique : il déglutit, bute sur le premier mot, souffle par le nez, chuchote entre ses dents, la voix se casse sur les deux derniers mots, puis il ferme la bouche. Une émotion précise par réplique (paniqué, honteux, furieux à voix basse), jamais « amused » ou « teasing » seuls.
3. **Écrire le texte comme on parle** : « c'est pas ce que tu crois », hésitations, prénom en début de phrase. Si Victor impose un texte mot pour mot, le garder tel quel.
4. Dans chaque clip du perso : `in the voice from @AudioN`, `says in everyday spoken French from France, the way a real person talks`.

Descriptions validées par Victor (repères pour choisir les propositions de voix) :
- Hélène (47 ans) : une femme d'une petite cinquantaine, alto chaude et basse, un peu voilée, douce et posée, une voix maternelle, jamais aiguë ni juvénile ; jeu : menton qui tremble, elle déglutit, voix qui se casse sur les derniers mots.
- Marc (50 ans) : un homme ordinaire de cinquante ans, voix naturelle et basse, un peu enrouée, la gorge sèche, rythme irrégulier, petites respirations, diction imparfaite.
- Léa (20 ans) : une femme ordinaire de vingt ans, voix naturelle, légère, fine et claire, diction de tous les jours, respirations audibles ; jeu : chuchoté paniqué entre ses dents.

Avec Omni, la hauteur de voix d'un perso bougeait d'un clip à l'autre (Marc : 169 Hz paniqué, 93 Hz froid). Avec la voix en référence, elle doit rester la même : comparer la hauteur entre les clips du perso et refaire celui qui s'écarte.

### D2. Décor : il n'est jamais redessiné

Deux méthodes refusées par Victor : générer chaque frame séparément (le décor change à chaque plan) et recadrer de grandes scènes (un seul côté de la pièce, trop lourd sur 3-4 min). Méthode retenue :

1. **Par lieu, trois vues vides en 16:9 4K** (`nano_banana_2`, `resolution: 4k`) : de face, caméra côté A, caméra côté B. Faire la vue de face d'abord (pièce vide, liste d'accessoires courte et figée), puis les deux autres avec la première en référence (`the exact same empty room… from a new camera position…`). Une fois validées, elles ne changent plus. Elles servent de **références décor** (@Image) dans chaque clip du lieu, avec ou sans frame de départ.
2. **Frame de départ retenue : chaque frame = un morceau d'une vue + les persos ajoutés.** Recadrer la vue en 9:16 au cadrage voulu (Pillow), l'envoyer (`media_upload` → `curl PUT` → `media_confirm`), puis `nano_banana_2` 2k : `Image 1 is the background plate: keep it exactly… Do not add, remove or move any object. Only add [persos]…`, planches persos en références.
3. **Changement de pose dans le même cadre** : éditer la frame précédente (`Keep image 1 exactly… Only change the poses and expressions`), ne pas repartir du décor.
4. **Plans parlés à deux** : celui à qui on parle est de dos au premier plan, en amorce floue ; une seule bouche visible. Un troisième perso visible est déclaré muet (`does not speak, mouth stays closed`).
5. **Tenue et accessoires écrits dans chaque prompt** (la cravate de Marc a disparu une fois). Personne ne tient un objet déjà posé dans le décor.
6. **Un plan par moment clé**, pas à intervalle fixe : un plan dure 4 s ou 7 s selon ce qui s'y joue. Varier les cadres et les vues : large, plan à deux, gros plan, insert d'objet.
7. **Une action clé se voit en entier.** Retour de Victor : la boîte cadeau était déjà au sol au début de l'insert. Il faut la voir tomber des mains jusqu'au sol : frame de départ avec l'objet dans les mains, et le prompt décrit la chute et l'impact.

### D3. Fiche de plan et contrôles

Fiche remplie avant le premier clip : lieu et vue · qui est dans le cadre et à quelle place (place fixe par perso, notée une fois) · qui parle, à qui, regard vers où · état de chaque perso (tenue, objets en main, larmes) · moment clé et émotion · durée · frame de départ oui / non.

Blocs du prompt vidéo, dans cet ordre : `ASSET ROLES` (chaque @Image et @Audio), `CONTEXT` (qui est qui : mari, femme, maîtresse), `CAST` (chaque nom relié à ce qu'on voit : tenue, place dans le cadre, de dos ou de face), `EYELINES` (`MARC keeps his eyes on HÉLÈNE in the left foreground the whole time; he never looks at LÉA and never at the camera`), `SHOT`, la réplique (`[PERSO], in the voice from @AudioN, says…`), `AUDIO` (`only this line is spoken, once… No music. No subtitles, no on-screen text`).

Contrôles après chaque frame : fond comparé à la vue vide, tenue comparée à la planche, place et regard comparés à la fiche. Après chaque clip : bande d'images (4 par seconde sur la première seconde et demie), mots transcrits, hauteur de voix, objets en double, perso qui change de place, décor comparé à la vue vide.

### D4. Réglages Muse pour le drama (à confirmer sur la première prod)

- `muse_video_2_0`, `generate`, 9:16 (tarif : voir « Les moteurs »). `In a single continuous shot, no scene cuts.` ; avec frame de départ : `The video opens exactly on @Image1.`
- Clips parlés : **5 s** (une réplique courte), avec `finished before the fourth second`, ou plus long si la réplique l'exige (≈ 2,5 mots/s). Clips muets : Happy Wan 720p, 3 à 4 s, recoupés au montage ; persos présents déclarés `mouths stay closed`.
- Écrire `exactly once… with no repeated words` (une réplique a été dite deux fois avec Omni).
- Objet tenu : `It stays held by the same arm from the first to the last frame; no second [objet] ever appears`.
- Filtre de sécurité (constaté avec Omni, à garder) : « femme en larmes + homme au premier plan » et « mari méprisant qui toise sa femme » étaient bloqués. Reformuler en scène de famille (`a quiet dramatic conversation between a husband and wife`), enlever `contempt`, `looks her up and down`, `looking down at her`.
- Références seules : avec Omni, le décor était réinventé. Avec Muse, vérifier sur la première prod ; si le décor change d'un plan à l'autre malgré les vues vides en référence, passer ces plans en frame de départ.
- `video_extend` (prolonger un clip) : non testé chez nous.

### D5. Axe, lumière, objets, fin de plan (ajouté le 26/11/2026)

Six règles reprises de l'analyse des prompts de Short Drama Studio (Higgsfield), demandées par Victor. Elles **complètent** D2 à D4 sans rien remplacer : la méthode reste un plan par clip. Elles ne s'appliquent qu'à la branche drama.

1. **Fiche de lieu : l'axe caméra.** Par lieu, noter une fois la ligne entre les persos qui se parlent et le côté de cette ligne où la caméra reste. Les vues côté A et côté B (D2 point 1) sont prises du même côté de la ligne, pour que chaque perso garde son côté d'écran dans le champ et le contrechamp, et que l'amorce floue reste toujours du même côté. Noter pour chaque vue qui est à gauche et qui est à droite de l'écran. Une vue qui inverse les côtés ne sert pas pour cet échange. Dans le prompt vidéo, à la fin de `CAST` : `The camera stays on the [window] side of the room: CLAIRE holds screen right, MARC screen left.`
2. **Une phrase de lumière par lieu et par moment.** Elle nomme la source, ce qu'elle éclaire et ce qui reste dans l'ombre (`The bedside lamp lights the pillows and the side of the bed; the door and the mirror stay dark`). Elle est recopiée mot pour mot dans chaque prompt de frame et de clip du lieu. Le même lieu à un autre moment (nuit, matin) a sa propre phrase, figée elle aussi. Quand le style a une mini-bible (étape 2), la phrase suit son régime de lumière.
3. **Taille réelle des objets.** Une ligne par objet qui compte, dans les prompts de frame et dans `CAST` : `at its real size: fits in a closed hand` (flacon : à l'échelle d'une main, comme à l'étape 3 ; brosse visage : environ un tiers de la largeur du visage).
4. **Chacun une seule fois.** Dans `CAST` : `In frame only: CLAIRE and MARC. Each character appears once; no one else enters the frame; background people never copy the face or hair of a main character.`
5. **Fin de plan tenue, jamais figée.** Après la réplique, le perso garde son regard et sa place jusqu'à la dernière image, en restant vivant : `…her eyes stay on him, she keeps breathing, eyes alive`. Pas de nouveau geste dans la dernière seconde : la coupe au montage est propre. Ce n'est pas une image gelée ; un clip qui se fige reste un défaut à refaire.
6. **Sons naturels nommés.** Dans `AUDIO`, après la réplique : le son de l'action visible, un seul par clip (`Natural sounds of the room only: the door slams shut`), puis `No added sound effects: no whoosh, no impact hit, no riser.`

À ne pas reprendre de Short Drama Studio : plusieurs plans avec timecodes dans un seul clip pour un dialogue (plans d'une seconde, images parasites), les mots de jeu que le filtre bloque (D4 : `contempt`, `looks her up and down`), les fenêtres de parole à la seconde (inutiles avec une réplique par clip).

## Annexe E — BRANCHE CHANSON : pubs hooks + body et clips sur chanson complète

Validée par Victor le 22/11/2026 après analyse de 16 prods sur chanson, passée en **références seules** le 20/12/2026 et en **Happy Wan 720p** le même jour (le process ne change pas, seul le moteur change ; Muse seulement pour un plan où un perso parle ou chante, E8). Elle s'applique **dès que l'audio est une chanson** (hooks + body sur pistes Suno, ou clip sur une chanson complète), sans poser la question. Elle s'ajoute aux étapes 0 à 9 et **prime en cas de conflit** ; `montage.py` et la livraison ne changent pas. Objectif : un clip émouvant, en accord avec la musique, où tout reste cohérent (place des persos, objets, décors) pendant que les angles varient souvent.

Ce qui faisait refaire, par fréquence : l'état de l'héroïne (trop mince, trop exagérée, air enceinte, le modèle qui la regonfle, une autre femme), le flacon, les incohérences de scène (persos placés différemment d'un plan à l'autre, comme sur le clip du mariage ; perso ou objet en trop), les images parasites, la méthode changée en cours de prod, les pistes Suno coupées avant la fin.

### E0. Le déroulé, dans cet ordre

1. **Piste** contrôlée (E1).
2. **Moments clés** listés et soumis à Victor dans le plan de prod, avant la première image (E2).
3. **Flacon, casting complet, états de l'héroïne** (E3), et voix des persos qui parlent ou chantent (E8).
4. **Lieux** : vues vides et plan de placement (E4).
5. **Références complètes** par plan (E5) ; frames seulement pour les plans retenus en 1c.
6. **Clips** (E6), **contrôles** (E7), puis previews, montage et livraison (étapes 6 et 7).

Refusé par Victor : la maquette en diaporama avant les clips (elle rallonge trop la prod). Ne pas la proposer.

### E1. La piste d'abord

- Dès que les pistes sont là : `montage.py transcribe`, puis vérifier pour **chaque version** que la chanson va jusqu'au bout (la dernière phrase du brief est chantée : offre, bouton) et comparer les paroles chantées au brief. Constaté : versions Suno coupées avant la fin (versions 3 et 5 sur plusieurs prods), chanson plus longue que le brief, paroles différentes.
- Tout écart est dit à Victor dans le plan de prod, avant la première image. Par défaut, les visuels suivent ce qui est chanté.
- **La chanson n'est pas donnée au moteur vidéo en référence** (sauf E8) : une pub a 3 à 5 versions sur un body commun, un body calé sur une version serait décalé sur les autres, et le calage se fait au montage.

### E2. Le découpage suit la chanson

- **Un plan par moment clé** : une parole forte, un changement d'état, le produit, un écran, une action. Jamais d'intervalle fixe. **Chaque angle est décidé par nous**, dans la fiche de plan et le prompt (cadrage, axe, mouvement de caméra) : on ne laisse pas le modèle choisir les coupes.
- La liste des moments (repère dans la chanson, parole, lieu, cadre, état) est soumise à Victor avant la première image : il garde la main sur le nombre de plans.
- **Un rôle par partie** : couplets = l'histoire, en plans moyens ; refrain = l'émotion, en gros plan sur le visage ou en plan large ; pont = le creux, un insert d'objet ; fin = la reprise du plan d'ouverture, même cadre, héroïne transformée (rime : frame de départ pour ces deux plans, la seconde en éditant la première).
- **Deux lumières** qui portent l'arc, fixées par couplet : froide et plate avant, chaude et dorée après.
- Coupes sur les mots chantés qui ouvrent chaque plan (ancres de `prod.json`) ; plans plus courts quand le tempo monte.
- Chaque hook et chaque plan de symptôme se comprend sans le son ; trois hooks = trois images vraiment différentes.

### E3. Héroïne, casting, flacon

- **États de l'héroïne** (avant, milieu, après) : trois planches tirées de la même image par retouche, donc le même visage, une tenue par état, validées côte à côte. Puis un tableau « quel état sur quel couplet ». Jamais deux états dans le même clip : chaque clip ne reçoit en référence que la planche de son état.
- **Casting complet** : une planche validée par perso, secondaires compris (mari, amie, invités) ; 3 options d'abord pour l'héroïne et les persos principaux (étape 2 bis). Chaque prompt liste qui est dans le plan et ajoute `no one else enters the frame`.
- **Flacon** : le flacon validé dans le style (étape 2) en référence sur chaque plan produit, avec une image « flacon en main » réussie quand elle existe. Règle d'objets écrite par plan : pipette sortie = flacon ouvert, une chose par main.

### E4. Lieux : la caméra bouge, rien d'autre ne bouge

- **Trois vues vides par lieu principal** (4 à 6 lieux par clip), méthode de l'annexe D2 point 1 ; une seule vue pour un lieu de passage. Elles sont passées en référence décor sur chaque plan du lieu.
- **Un plan de placement par lieu** : chaque perso et chaque objet a une place fixe (qui est à quelle table, de quel côté, ce qui est posé où), notée par écrit et montrée sur un plan large de référence. Victor le valide une fois ; ce plan large est lui aussi passé en référence, et la place de chacun est écrite dans chaque prompt du lieu.
- **La variété vient du cadre** : large, moyen, gros plan visage, insert d'objet, par-dessus l'épaule. On change d'angle et d'échelle souvent, sur la même mise en place ; jamais deux plans voisins au même cadrage.
- **L'émotion vient des gros plans aux paroles fortes** : visage, regard, mains, objet qui raconte. Les plans larges situent.

### E5. Références par plan (et frames quand elles sont retenues)

- **Par défaut, références seules**, très complètes : planche du perso dans son état, vue vide du lieu, plan de placement, flacon, objets du plan. Tenue, place et objets en main écrits dans chaque prompt.
- **Texte à l'écran** (écran de téléphone, page produit, pancarte, badge) : l'image exacte de l'écran ou de la page en référence, texte relu lettre à lettre, et le texte exact entre guillemets dans le prompt avec `text never changes, never morphs`. Si le texte se déforme : passer ce plan en frame de départ.
- **Frame de départ** pour les plans retenus en 1c (rime, révélation, cadre exact) : un recadrage d'une vue vide + les persos ajoutés à leur place ; un changement de pose = une édition de la frame précédente (annexe D2 points 2 et 3).
- **Moment clé avec une action** (transformation, flacon qu'on prend, objet qui tombe) : l'action est décrite du début à la fin dans le prompt, pour qu'elle se voie en entier ; frame de départ si elle a déjà raté une fois.
- **Une fiche par plan** avant le premier clip : lieu et vue, qui est où, état, objets en main, ce qu'on doit ressentir, durée, références.

### E6. Clips : un plan par clip, trois durées

- Happy Wan 720p (`generate_audio: false`) anime **un seul plan par clip** (`one single continuous shot, no cuts`), clips **muets** (`No speech, no voice, no music`). La durée dépend de ce qui se passe :
  - **courts, 3 à 5 s** : gros plans d'émotion, inserts, flacon, écrans avec texte, tout plan où l'état de l'héroïne compte. Une action, un geste ;
  - **moyens, 6 à 10 s** : une action avec un début et une fin (elle va au miroir, elle ouvre la porte) ;
  - **longs, 15 à 30 s** : seulement là où rien de précis ne doit se passer (refrain d'ambiance, marche, danse). Le modèle y gère la mise en scène : prompt découpé shot par shot avec timecodes repartant de 0 (`Shot 1 (0-4s): …`).
- **Le jeu s'écrit en gestes**, pas en adjectifs : `she lowers her eyes, exhales, closes her hand around the ring`, jamais `she is sad`. Un geste par clip et un mouvement de caméra nommé (avancée lente sur l'émotion).
- Plan avec texte : caméra quasi fixe, `text never changes, never morphs`.
- Ordre de grandeur sur une chanson complète de 4 min : 30 à 35 clips (estimation), ≈ 260 s de clips ; à 2 crédits/s en Happy Wan 720p, ≈ 520 crédits (≈ 26 €), à annoncer dans le plan de prod.
- Flacon en gros plan, ou décor qui dérive après deux relances : frame de départ (`start_image` seule), sinon MAGI-2 pour ce plan.

### E7. Contrôles : corriger avant de montrer

- Après chaque frame (s'il y en a) : fond comparé à la vue vide, place comparée au plan de placement, état comparé à la planche, flacon et étiquette, texte relu.
- Après chaque clip : bande d'images lue en entier (état qui change, perso ou objet en trop, décor ou place qui change, texte déformé, image parasite). Les premières images d'un clip en mode références (décor vide, planche perso) sont coupées d'office : clé `head` de `prod.json`.
- Les défauts repérés sont refaits avant la preview (seulement le clip fautif) et dits en une ligne ; ils ne sont pas listés à Victor pour qu'il les redemande.
- `"film_weave": false` hors concept vintage.

### E8. Persos qui parlent ou chantent sur une chanson (au cas par cas)

Proposé dans le plan de prod quand ça ajoute du charme au concept ; Victor tranche.
- Ces plans-là sont des **clips Muse** (le reste reste en Happy Wan), mêmes références que les plans muets du perso.
- **Un perso dit une réplique** par-dessus la chanson : sa voix validée en @Audio (étape 2 ter). Au montage : plan listé dans `voice` en mode `duck`, la chanson est baissée pendant la réplique (annexe A, étape 7).
- **Un perso chante une ligne de la chanson** : le passage exact de la piste (≤ 30 s) en @Audio, `[PERSO] sings along to @Audio1, lips perfectly in sync`. Seulement dans un hook, ou dans le body si ces paroles sont identiques dans toutes les versions. Non testé chez nous : faire un essai de 4 s au premier cas.

## Annexe F — BRANCHE RÉALISTE : un humain réaliste qui parle, Muse 2 (b-roll en Happy Wan)

Ajoutée le 22/11/2026 (en Omni 1.2), passée en Muse 2 le 20/12/2026 ; b-roll et plans muets en Happy Wan 720p depuis le même jour. Elle s'applique dès qu'**une personne réaliste parle à l'écran** (UGC au téléphone, présentatrice, témoignage, expert, Anne), sans poser la question. Elle ne touche ni à la branche drama (annexe D) ni aux persos stylisés (annexe C). Objectif : on croit à une vraie personne filmée, par les gestes, les mains, la voix et la cohérence d'un clip à l'autre.

Origine des règles : **[T]** guides de plateformes tierces (non vérifiés chez nous), **[N]** constaté sur nos prods (drama du 22/11, UGC VIP, vidéos d'Anne, souvent avec Omni : à reconfirmer avec Muse en étape 8).

### F0. Le déroulé, dans cet ordre

1. **Script découpé en répliques** : une phrase ou une idée par clip, 5 à 7 s (F4). Aucun plan où personne ne parle, sauf b-roll. **Vidéo mixte** (1b) : les phrases qui n'ont pas besoin de la bouche à l'image passent en voix off Flora (même voix que l'@Audio) sur des b-rolls Happy Wan, au lieu d'une vidéo parlée en arrière-plan + b-roll par-dessus.
2. **La personne** : un portrait de référence validé (F1).
3. **Voix** : 3 propositions (étape 2 ter) ; Victor choisit à l'oreille. Anne : sa voix validée de la bibliothèque.
4. **Frame de départ ou références seules** (décision de 1c). Souvent inutile en UGC simple face caméra : portrait + décor en références suffisent. Frame de départ quand le cadre, l'objet en main ou le décor exact comptent. Victor valide les frames s'il y en a.
5. **Clips** Muse pour les répliques (F2, F3), **b-roll en Happy Wan 720p** (mêmes références de la personne et du lieu, `No speech, no music`), **contrôles** (F5), puis montage et livraison (étapes 6 et 7).

### F1. Références et frames : une vraie personne, pas une image de pub

- `nano_banana_2` 2k. Décrire une photo prise au téléphone : `candid smartphone photo, natural window light, natural skin texture with pores and fine lines, no filter, no retouching, ordinary clothes, slightly imperfect framing`. Jamais « cinematic », « flawless », « studio beauty lighting ». [T][N]
- Décor habité : objets du quotidien en arrière-plan, rien de neuf ni de trop rangé.
- La personne fait son âge (règles casting de l'étape 2). Nouvelle personne inventée : 3 options d'abord (étape 2 bis). Personne réelle (Anne) : ses vraies photos en référence, ses lunettes noires, pas d'options.
- **Mains** : `exactly two hands, five fingers each`. Soit entièrement dans le cadre, soit entièrement hors cadre, jamais coupées au bord. Au repos ou tenant **un seul** objet. Flacon : element validé, étiquette face caméra, à l'échelle d'une main. [N]
- Même personne sur plusieurs plans : le portrait validé en référence sur chaque clip (ou chaque frame partie du portrait par édition), avec tenue, coiffure et bijoux écrits dans chaque prompt. Même lieu sous plusieurs angles : vues vides de l'annexe D2.
- Incrustation sur un b-roll ou une page : la personne sur fond vert uni, éclairage égal (méthode UGC VIP du 16/10) ; Victor détoure.

### F2. Le prompt vidéo (en anglais, réplique en français)

```
[ASSET ROLES] @Image1 [is the opening frame: the video opens exactly on it | defines NOM: preserve face, hair, glasses and clothing exactly]. @Image2 defines the room. @Image3 defines the product bottle (label facing the camera, fits in one hand). @Audio1 is NOM's voice.
In a single continuous shot, no scene cuts.
LOOK: Real phone footage filmed by an ordinary person, handheld with a slight natural shake, less polished, natural skin texture, no filter. Everything stays entirely natural.
PERSON: [NOM], [âge], [tenue], [où elle est, ce qu'elle tient].
ACTION: [un geste : quelle main, d'où il part, où il finit]. She blinks, breathes, tilts her head slightly; her eyes stay on the lens with one brief glance away.
LINE: [NOM], in the voice from @Audio1, says to the camera in everyday spoken French from France, the way a real person talks, exactly once, with no repeated words, finished before the [N]th second: "…"
AUDIO: Only this line is spoken. Quiet room tone of [lieu]. No music. No subtitles, no on-screen text, no captions.
```

- La voix vient de l'extrait validé (@Audio), le même dans tous les clips de la personne. Le prompt dirige le jeu, pas le timbre (pas d'étiquettes techniques de voix, annexe D1). [N]
- L'audio est toujours décrit : sans consigne, le modèle choisit sa propre bande-son. Les exclusions s'écrivent en phrases courtes à la fin. [T]
- Texte écrit comme on parle ; « Lynaé » pour la marque. [N]

### F3. Gestes et mains

- **Un geste par clip**, simple, décrit du début à la fin : `her right hand lifts the bottle to chest height and holds it still, label facing the camera; her left hand rests on her lap`. [N]
- **Tenir et montrer plutôt que manipuler** : ouvrir le flacon, presser la pipette ou appliquer un produit donnent des mains ratées. Si le geste compte, le sortir du plan parlé et en faire un insert court, avec frame de départ si besoin. [T][N]
- Sans objet : `subtle natural hand gestures while speaking`, puis `hands return to rest`. [T]
- Pas d'action de contact entre deux personnes dans un plan parlé. [T]
- Plan à risque (mains et flacon en gros plan) : deux prises, garder la meilleure. [T]

### F4. Réglages et limites

- **720p** natif (tarif Muse : voir « Les moteurs »). Durées : 4 à 30 s.
- **Clip parlé : une réplique, 5 à 7 s.** Repère : 2,5 mots par seconde, 20 mots au plus ; au-delà, couper en deux clips. [T][N]
- **Une seule bouche visible par clip.** Deux personnes : plans alternés, ou celui à qui on parle de dos en amorce (annexe D2, point 4). [T][N]
- Français : l'accent québécois sortait souvent avec Omni ; avec la voix française en référence, vérifier quand même à l'écoute. [N]
- Références seules : vérifier sur la première prod que le décor reste le même d'un clip à l'autre ; sinon frame de départ. [N]
- Filtre de sécurité sur le prompt, l'image et la vidéo : reformuler, ne pas insister. [T][N]

### F5. Contrôles, avant toute preview

- **Mots** : transcription (`faster-whisper medium`), réplique exacte, dite une seule fois.
- **Voix** : hauteur comparée entre les clips de la personne (`librosa.yin`). L'accent et le naturel se jugent à l'oreille, donc par Victor : le dire.
- **Image** (bande de 4 images par seconde) : doigts en trop ou fondus, objet qui change, étiquette, bouche fermée avant et après la réplique, regard, arrière-plan stable, aucun texte ni sous-titre apparu.
- **Son** : aucune musique, aucune seconde voix.
- Refaire seulement le clip fautif et le dire en une ligne.

## Annexe G — Traduction intégrée : FR + 4 langues (IT, EN UK, ES, DE)

Ajoutée le 20/12/2026, pour les **nouvelles** vidéos oneshot, quand Victor répond « les 4 langues » en 1a. Les winners déjà produits se traduisent avec le skill `traduction`, qui reprend le process de leur création. Pour la technique détaillée (carte de parole, HeyGen une réplique par job, Genjutsu Lite et son recalage, sous-titres ≤ 640 px, 7 contrôles, arborescence, récap en €), **suivre le skill `traduction`** : cette annexe dit seulement ce qui change quand la traduction est intégrée à la prod. Règle 80/20 du skill `traduction` : rien n'est refait qui n'est pas vraiment nécessaire.

Objectif : les 4 langues livrées **≈ 15 min par langue après la validation FR** (moins pour une vidéo en voix off), parce que tout le reste est fait pendant la prod FR.

### G1. Pendant la prod FR (rien n'attend la validation)

1. **Textes** : verbatims IT, EN, ES, DE de Victor ou Raph, repris mot pour mot. S'ils manquent : Claude traduit (naturel, publicitaire, langue du marché), avec la rétro-traduction FR dans le plan de prod ; Victor peut corriger d'un mot. Les ancres de `prod.json` sont écrites **dans chaque langue** à ce moment-là.
2. **Voix off** (types voix off et vidéo mixte) : les 4 voix off sont générées sur Flora **pendant la file vidéo FR**, avec les voix de la bibliothèque G2. Quelques centimes : si le texte FR change à la validation, on les refait. Puis `montage.py prod_{LANG}.json transcribe` en arrière-plan.
3. **Chanson** : les versions Suno de chaque langue viennent de Victor. Les transcrire dès qu'elles arrivent. Une langue sans chanson n'est pas produite : le dire, sans bloquer les autres.
4. **Plans parlés (Muse)** : rien à faire avant la validation FR, sauf préparer la carte de parole (skill `traduction`, 2b) à partir des clips Muse, qui sont déjà propres (pas de sous-titres, pas de musique).
5. **Textes à l'image** : à la planche des frames et à la QA des clips, noter les 0 à 2 éléments français vraiment clés (skill `traduction`, 2c). Ne pas changer la prod FR pour faciliter la traduction (règle de Victor) : ils seront corrigés en Genjutsu Lite.

### G2. Bibliothèque des voix par langue

Une voix native par langue et **par profil** (narratrice de 50 ans, femme de 30-40 ans, homme mûr, voix énergique…), choisie une fois puis réutilisée, notée dans `references/learnings.md` (langue → profil → modèle Flora, `voice_id` ou `voice_name`). Première fois pour un profil : 3 propositions envoyées à Victor en fichiers joints, comme à l'étape 2 ter. Point de départ : IT femme pub = Aida `QttbagfgqUCm9K0VgUyT`. Les persos qui parlent à l'écran gardent **leur** voix grâce à HeyGen (G3), donc pas de bibliothèque pour eux.

### G3. Après la validation FR, par type de plan

| Ce qui est à l'écran | Ce qu'on fait par langue |
|---|---|
| Plans muets (Happy Wan) | **rien** : les mêmes clips dans toutes les langues |
| Voix off, chanson | nouvelle piste (G1) ; `prod_{LANG}.json` = copie de `prod.json` avec `lang` (`it`, `en`, `es`, `de`), `numbers: {}`, pistes, ancres, `hook_text`, `body_text`, `caption` et textes de `voice` traduits ; mêmes ids de plans. `montage.py` recale chaque plan sur les mots de la nouvelle piste. Répliques à l'écran dans ces vidéos : `"clips": "clips_{LANG}"`, un dossier avec les mêmes clips muets (liens) et les clips parlés doublés par HeyGen sous le même nom |
| Plans parlés (Muse) | HeyGen, une réplique par job, les 4 langues dans un seul `create_video_translation_batch` (skill `traduction`, 4 C/D/E). Le perso garde sa voix. Si le lip sync ne tient pas sur une réplique après une relance : refaire **cette réplique seule** en Muse, voix du perso dans la langue cible en @Audio (extrait Flora natif proche de sa voix FR) |
| Texte clé à l'image (0 à 2) | Genjutsu Lite (skill `traduction`), jamais de plan refait |
| Flacon | jamais modifié |

Sous-titres, cartons, badges et CTA : toujours traduits, calés sur la nouvelle voix (`subs_xl` comme le FR ; allemand : blocs plus courts, aucun bloc au-delà de 640 px).

### G4. Rendu, contrôles, livraison

- Chaque langue est montée, contrôlée et rendue **dès qu'elle est prête**, sans attendre les autres ; une seule langue rend à la fois (2 cœurs), les autres se préparent pendant ce temps.
- Même format que la livraison FR, suffixe de langue : `montage.py prod_IT.json deliver "{TITRE}_IT"` → `HOOK_{n}_{TITRE}_IT.mp4`, un zip par langue (≤ 400 Mio chacun).
- Contrôles du skill `traduction` (étape 6) : texte mot pour mot, synchro, voix, lip sync, aucun mot français oublié dans les sous-titres et textes du montage.
- Récap final : durée réelle par langue et coût en € par langue (Flora, HeyGen, Higgsfield), points à écouter (voix d'un nouveau profil, rétro-traductions).

## Fichiers

- `references/learnings.md` — journal qualité, bibliothèque des flacons stylisés et **bibliothèque des voix validées**, lu en étape 0, complété en étape 8.
- `references/sunday.md` — archive de la prod SUNDAY (Seedance, 29/08) : exemple de concept au geste univoque et de rime, à lire pour l'écriture du concept seulement.
