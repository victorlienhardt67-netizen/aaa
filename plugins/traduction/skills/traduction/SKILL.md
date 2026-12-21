---
name: "traduction"
description: "Traduire une vidéo Lynae FR validée (hooks + body) en IT, EN UK, ES et DE d'un coup, sans aucune question : voix Flora/HeyGen, sous-titres et textes du montage traduits, éléments clés en Genjutsu Lite, aucun plan refait sans nécessité, récap en €. Pour les winners déjà produits, avec le process de leur création. Déclencher sur « traduction », « /traduction », « traduis » ou « traduis-la ». Les nouvelles vidéos oneshot se traduisent dans oneshot."
---

# /traduction — adaptation d'une vidéo Lynae FR vers une autre langue

**Toujours en mode autonome** (mis à jour le 21/12/2026) : dès que « traduction » est tapé, le skill déroule tout jusqu'aux zips et au récap, **sans poser de question ni attendre de validation**, même pour une seule vidéo. Les règles du « Mode autonome » ci-dessous priment sur toute phrase du skill qui dirait « annoncer à Victor », « montrer à Victor » ou « signaler avant » : dans ces cas, on ne lance pas l'action risquée, on la note dans le récap et on continue.

## Langues cibles (mis à jour le 20/12/2026)

Marchés : **Italie, Royaume-Uni, Espagne, Allemagne**. Chaque vidéo FR validée est traduite **dans les 4 langues à la fois**, sauf si le brief en demande moins. Tout ce qui suit vaut pour chaque langue.

| Code | Marché | HeyGen (`outputLanguages`) | Longueur vs FR | Voix off Flora (type A) | Points d'attention |
|---|---|---|---|---|---|
| IT | Italie | `Italian` (validé), ou `Italian (Italy)` | ≈ +20 % | Aida `QttbagfgqUCm9K0VgUyT` | élisions à recoller (2b), accents è à ù |
| EN | Royaume-Uni | `English (UK)` | ≈ −10 % | voix britannique native à choisir au 1er lancement (`creative_list_voices`, accent british, advertisement), puis la noter ici | orthographe britannique (colour, -ise), pas d'américanismes |
| ES | Espagne | `Spanish (Spain)` | ≈ +20-25 % | voix d'Espagne (castillan, pas latino) à choisir au 1er lancement, puis la noter ici | ¿ ¡ ñ et accents, vouvoiement/tutoiement comme le ton FR |
| DE | Allemagne | `German (Germany)` | ≈ +30 % | voix allemande native à choisir au 1er lancement, puis la noter ici | mots composés très longs (sous-titres, étape 5), ä ö ü ß, « du » pour une pub grand public |

Suffixes de fichiers : `_IT`, `_EN`, `_ES`, `_DE`. Une langue ajoutée plus tard (ex. Pologne) suit le même schéma : une ligne de plus dans ce tableau.

## Winners déjà produits : le process de leur création (ajouté le 20/12/2026)

Ce skill sert aux **vidéos déjà produites** (winners de ces derniers mois, mode lot du Sheet). Les **nouvelles** vidéos oneshot se traduisent dans le skill `oneshot` (annexe G), qui renvoie ici pour la technique.

Une vidéo déjà produite se traduit **avec les outils et la méthode de sa création**, pas avec le process oneshot du moment :
1. **Retrouver le process d'origine**, avant toute génération, dans la conversation de la vidéo ou dans son archive `SOURCES_{TITRE}/` (présente pour les vidéos livrées depuis le 20/12) : moteur de chaque plan (Kling 3, Kling 4, Omni 1.2, Seedance, Muse, Happy Wan…), modèle image, voix (Flora, ElevenLabs, voix d'Omni), réglages de montage. Le noter en tête du récap (« process d'origine : Omni 1.2 720p, VO Flora Ingrid »).
2. **Toute régénération** (cas exceptionnels de l'étape 4) se fait avec **le même moteur et les mêmes réglages que le plan d'origine**, même si ce moteur n'est plus utilisé pour les nouvelles prods. Un plan Omni se refait en Omni, un plan Kling en Kling, un plan Muse en Muse.
3. Le montage d'origine (cuts, b-rolls, transitions, style des sous-titres) est repris tel quel ; seuls la voix, les sous-titres, les textes du montage et les 0 à 2 éléments clés changent.
4. Process d'origine introuvable : prendre le plus probable d'après les clips (style, durée, son) et le signaler dans le récap.

## Une analyse, quatre sorties

Le travail lourd n'est fait **qu'une fois** par vidéo, quelle que soit le nombre de langues :
- **une seule fois** : récupération des sources propres, carte de parole (2b), audit des éléments clés (2c), découpe des répliques, upload des clips vers HeyGen, stem musique + SFX, structure du montage ;
- **par langue** : script cible et budget de longueur (3), doublage HeyGen ou voix Flora, éléments clés de hook en Genjutsu (si besoin), sous-titres, cartons, badges et CTA, contrôles (6), zip.

HeyGen : le SRT est **propre à chaque langue**, et un job n'accepte qu'un seul SRT. Il y a donc **un job par réplique et par langue** (`outputLanguages` = la seule langue de son SRT), tous envoyés ensemble dans `create_video_translation_batch`. Ne jamais mettre les 4 langues dans un même job avec un SRT : les 4 langues recevraient le même script. Un batch accepte 100 jobs au plus : au-delà (ex. 30 répliques × 4 langues), découper en 2 ou 3 batchs lancés à la suite.

Ordre : tout est lancé en parallèle. Une langue terminée est montée et contrôlée sans attendre les autres.

## Mode lot : lancement des winners via Claude in Chrome (ajouté le 20/12/2026)

Victor et Raph remplissent un **Google Sheet**, une ligne par vidéo. Un agent Claude in Chrome le parcourt la nuit. Pour chaque ligne, il fait l'étape A dans une nouvelle discussion, puis l'étape B dans la conversation d'origine de la vidéo. Il télécharge les zips et remplit le statut. Ce skill gère les étapes A et B.

### Entrée : une ligne du Sheet

`N° | NOM_VIDEO | BRIEF_FR | IT | EN | ES | DE | CONVERSATION | STATUT`

- `BRIEF_FR` : le brief exact utilisé pour la vidéo française.
- `IT`, `EN`, `ES`, `DE` : le verbatim de chaque langue, **découpé avec les mêmes balises que le FR** : `[HOOK 1] … [HOOK 2] … [BODY] …`. Ce sont les balises qui associent chaque texte au bon fichier. Une langue vide n'est pas produite (aucune traduction maison en mode lot).

### Étape A : retrouver la conversation (nouvelle discussion)

Message reçu : `/traduction trouver` + `NOM_VIDEO` + `BRIEF_FR`.
1. Chercher dans les anciennes conversations (`conversation_search`) avec **3 extraits distincts** du brief, recopiés mot pour mot : le début du hook 1, une phrase du body, un nom propre (perso, lieu). Puis avec `NOM_VIDEO`.
2. Garder la conversation où le brief a été collé **et** où la vidéo a été produite et livrée (clips, montage, zip). Plusieurs candidates (versions, reprises) : prendre la dernière livraison validée par Victor.
3. Répondre en **une seule ligne**, sans rien d'autre :
   `CONVERSATION: <lien> | CONFIANCE: haute|moyenne|basse | <raison en 10 mots>`
   Si rien n'est trouvé : `CONVERSATION: introuvable | <ce qui a été cherché>`.

### Étape B : traduire dans la conversation d'origine

Message reçu : `/traduction lot` + `NOM_VIDEO` + `BRIEF_FR` + les 4 verbatims.
1. **Vérifier que c'est la bonne conversation** : le brief collé doit correspondre au brief de cette conversation, à la reformulation près. Sinon, s'arrêter avec `STATUT: ÉCHEC — mauvaise conversation`.
2. **Sources propres** (sans sous-titres ni textes) : les chercher d'abord dans l'archive `SOURCES_{TITRE}/` (vidéos livrées depuis le 20/12), puis dans `/mnt/user-data/outputs` et dans les fichiers joints de la conversation. Ces fichiers survivent au redémarrage du conteneur, contrairement à `/home/claude`, qui est vidé. Sinon, les reconstruire à partir des clips Higgsfield de la prod et des réglages de montage écrits dans la conversation, en vérifiant le résultat contre la version FR livrée.
3. **Verbatim strict** : chaque texte est repris **mot pour mot**, sans reformuler ni resserrer. Balise `[HOOK n]` → fichier `HOOK_n`. Si le nombre de hooks ne correspond pas à la vidéo FR : `À VÉRIFIER`. Si une réplique déborde de sa fenêtre de plus de 15 %, on ne touche pas aux mots : rallonger le plan au montage (règle 4bis) et le noter.
4. Production 80/20 dans les langues fournies, contrôles (étape 6), zips (étape 7).
5. **Finir par une seule ligne**, la dernière du message, que l'agent recopie dans le Sheet :
   `STATUT: OK|À VÉRIFIER|ÉCHEC — <raison courte> — <coût total en €> — <zips livrés>`

## Mode autonome (toujours actif)

Que le skill soit lancé sur une vidéo, une liste de vidéos ou une ligne du Sheet, il ne pose **aucune question** et ne s'arrête jamais :
- **Script cible absent** pour une langue : en mode lot (Sheet), ne pas produire cette langue et le noter. Hors Sheet, le traduire soi-même (naturel, publicitaire, langue du marché) et mettre la rétro-traduction FR dans le récap.
- **Plan qui devrait être régénéré** : ne pas le régénérer, le noter dans le récap et continuer.
- **Clip chanson** (type B) : il faut la chanson refaite dans Suno par Victor dans chaque langue. Mettre la vidéo de côté dans le récap et passer à la suivante.
- **Voix off d'une langue sans voix fixée dans le tableau** : prendre la meilleure voix native trouvée et la noter dans le récap pour écoute, sans attendre. Le skill installé ne peut pas se modifier lui-même : c'est Victor qui la reporte ensuite dans le tableau, pour que toutes les vidéos gardent la même voix.
- **Doute** (sources introuvables, conversation ambiguë) : choisir l'option la plus probable, la signaler dans le récap.
- **Crédits** : vérifier les soldes HeyGen et Higgsfield avant chaque vidéo. S'il n'y a plus assez pour les 4 langues, s'arrêter et le dire (c'est le seul cas d'arrêt).

Objectif : une version traduite **propre, sans décalage**, en **15-25 min** de prod pour une vidéo de 2 min avec 5 hooks. Victor ne doit rien avoir à corriger derrière.

## Règle d'or : 80/20, on envoie du volume (Victor, 19/12)

La traduction sert à sortir **beaucoup** de vidéos traduites, vite et pour pas cher. On traduit et on adapte comme avant (voix, script, synchro, sous-titres), mais **on ne refait rien qui n'est pas vraiment nécessaire**.

- **Toujours traduit** (c'est ce que le spectateur lit et entend) : la voix, les **sous-titres**, les **textes ajoutés au montage** (cartons, badges, boutons, CTA) et les éléments à l'image **au cœur d'un hook**.
- **Laissé en français, et c'est OK** : tout le reste de ce qui est intégré à l'image. Affiches, enseignes, bus, étiquettes en décor, écrans en arrière-plan, plaques, packaging secondaire, éléments culturels. Exemple de référence : le bus et les affiches qu'on avait corrigés au Genjutsu, on **ne les referait pas** aujourd'hui.
- **Aucun plan refait** sauf s'il est impossible de faire autrement (voir étape 4, « Régénérer »).
- Dans le doute, on ne corrige pas.

## 0. Entrées

Le skill se lance en général **directement dans la conversation du concept fini** : y reprendre le projet Higgsfield, les rushes, la voix, les frames et le montage validé. Ne rien redemander de ce qui s'y trouve déjà. Toujours traduire **tous les hooks + le body, dans toutes les langues demandées** (par défaut les 4).

- La vidéo FR validée : le zip de livraison (HOOK_1…5 + body, ou les vidéos montées complètes).
- **Les scripts traduits** fournis par Victor ou Raph dans le brief (une version par langue). S'il en manque un, le traduire soi-même avec une rétro-traduction FR dans le récap, sans attendre (mode autonome) ; hors mode autonome, le signaler en une ligne et continuer de la même façon.
- Si elles existent, les **sources propres** : A-roll parlé sans musique, sans sous-titres, sans texte, sans b-roll, et le stem musique + SFX. Sinon, les retrouver sur Higgsfield (projet du concept) et refaire le montage à partir du rendu FR, qui sert de référence de timing.
- Ne **jamais** traduire un export final avec des sous-titres incrustés : les textes FR resteraient à l'image.

## 1. Lancer en parallèle dès le départ

Pour gagner du temps, tout ce qui ne dépend pas d'autre chose démarre en même temps :
- l'upload des sources vers HeyGen (`create_asset_upload_batch`, PUT, `complete_asset_batch`) ;
- les analyses (étape 2) ;
- les plans à refaire (étape 4), dès que l'audit les a listés.

Noter l'heure de début, et le solde HeyGen (`get_current_user`) et Higgsfield avant toute génération.

## 2. Analyse (obligatoire, avant toute génération)

### 2a. Type de vidéo

Reconnaître le type, puisqu'il fixe la démarche de l'étape 3 :

| Type | Exemple | Démarche |
|---|---|---|
| A. Voix off Flora sur plans muets (Kling, Happy Wan…) | Timeline 17 jours | Nouvelle voix Flora + recalage du montage |
| B. Clip chanson Suno | Le Gringalet | Chanson refaite en langue cible dans Suno (Victor) + recalage |
| C. Humain réaliste face cam, 1 voix | Anne, alerte formulation | HeyGen, 1 locuteur |
| D. Réaliste 2 voix (micro-trottoir, interview, podcast, appel) | Le Colonel | HeyGen, 2 locuteurs |
| E. Persos animés qui se parlent (Pixar, drama) | La chambre de Jade | HeyGen, 2+ locuteurs, pauses de réaction verrouillées |
| F. Perso stylisé en lip sync sur une voix Flora | — | Voix Flora cible + HeyGen `create_lipsync` |
| G. Hybride | — | Découper par segments et appliquer à chacun sa démarche |

### 2b. Carte de parole (c'est elle qui empêche les décalages)

Pour chaque fichier, hook par hook et body :
1. Transcription FR mot à mot avec les timings (faster-whisper, `word_timestamps=True`). Pour la langue cible, **recoller les élisions** (`dall'`, `l'`, `un'` + mot suivant) en un seul mot, sinon les ancres (« accumulo » dans « all'accumulo ») et les fins de sous-titres se décalent ; la recherche d'ancre compare aussi la partie après l'apostrophe.
2. Fenêtres de parole réelles avec `silencedetect` (−32 dB, 0,25 s). **Ne jamais se fier aux segments Whisper pour le minutage** : ils avalent les silences. C'est l'erreur du premier test Jade, où la fille parlait sur son plan de réaction muet.
3. Qui parle dans chaque fenêtre : hauteur de voix (pyin) + plan à l'image. Les **plans muets** (réaction, silence, b-roll) sont marqués « muet » et doivent le rester.

### 2c. Audit rapide des éléments FR à l'écran (80/20)

La vidéo FR est **déjà validée** : persos, gestes, voix et montage sont bons. On ne cherche **que** les quelques éléments FR intégrés à l'image qui comptent vraiment ; tout le reste reste en français.

Un coup d'œil rapide suffit (une image par seconde, surtout sur les **hooks**). Un élément intégré à l'image n'est corrigé (Genjutsu, étape 4) que s'il remplit **les deux** conditions :
1. il est **au cœur du message**, en général dans un hook : la voix ou le perso en parle directement, ou c'est le texte/l'objet sur lequel repose l'accroche (ex. le Levothyrox nommé dans le hook, l'écran qu'on est censé lire pour comprendre le hook) ;
2. il est **bien lisible** : gros, net et assez longtemps à l'écran pour qu'un spectateur de la langue cible se dise « c'est du français ».

Tout le reste **reste tel quel, sans discussion** : affiches et enseignes de décor, bus, étiquettes en arrière-plan, éléments du body qui illustrent sans porter le message, textes qui passent vite, détails culturels (marques locales, plaques, voitures, prises, billets…). Pas d'audit culturel séparé.

En pratique : **0 à 2 éléments** par vidéo, souvent 0.

Les textes ajoutés au montage (sous-titres, cartons, badges, boutons, CTA) sont traités à part, à l'étape 5 : eux sont **toujours** traduits, aucun texte français ne doit y rester.

### 2d. Plans produit

Le flacon et l'étiquette Lynae ne sont **jamais** modifiés : un packaging avec du texte en anglais est prévu.

→ S'il y a des éléments clés à corriger, les lancer directement en Genjutsu (c'est rare et peu cher, < 1 € le passage) et les lister dans le récap. Une **régénération** de plan, elle, est annoncée à Victor avec la raison et le coût en € avant d'être lancée. S'il n'y a rien à corriger (cas le plus fréquent), enchaîner sans attendre.

## 3. Script cible calé sur la carte de parole

- Une réplique par fenêtre de parole FR, avec les mêmes bornes début/fin à ±0,1 s.
- **Budget de longueur** : l'italien est environ 20 % plus long que le français. Si une réplique dépasse sa fenêtre de plus de 5 % à débit naturel, la resserrer *avant* la génération : on garde le sens, les mots-clés et les chiffres, on enlève les mots de remplissage. Ne jamais compter sur HeyGen pour accélérer.
- **Mots imposés** : le texte fourni par Victor ou Raph est repris **mot pour mot, jamais resserré** (même règle qu'en mode lot). S'il déborde de sa fenêtre de plus de 15 %, on garde les mots et on rallonge le plan (règle 4bis), en le notant dans le récap. Le resserrage à 5 % ci-dessus ne vaut que pour les scripts traduits par Claude.
- **Budget de longueur par langue** (tableau des langues) : l'allemand et l'espagnol débordent le plus, il faut les resserrer en priorité. L'anglais est plus court : laisser la réplique finir naturellement plus tôt dans sa fenêtre, sans meubler ni ralentir.
- Glossaire de marque, **un par langue, nommé exactement `Lynae IT`, `Lynae EN`, `Lynae ES`, `Lynae DE`** : Lynae (ne jamais traduire, prononcer « Lynaé »), les noms des 3 plantes, « lymphe ». Toujours chercher d'abord avec `list_brand_glossaries` et réutiliser celui qui porte ce nom ; ne le créer (`create_brand_glossary`) que s'il n'existe pas, pour ne jamais avoir de doublons. Existant : `Lynae IT` = `7dd7e0686a94450097dc82e0a79dd919`.

## 4. Production selon le type

### A. Voix off
1. Flora, `t2a-elevenlabs-tts-v3`, **voix native de la langue cible** adaptée au concept. Italien femme pub : Aida `QttbagfgqUCm9K0VgUyT`. Chercher les autres avec `creative_list_voices` (languages, gender, age, use_cases advertisement).
2. Découper en morceaux de 450 caractères maximum, coupés aux fins de phrase. Body et hooks générés en parallèle dans un seul `flora_create_generations`.
3. Même traitement que la VO FR : ×1,16 et blancs coupés, sans jamais couper un mot.
4. Recalage : chaque plan démarre sur le mot d'ancrage équivalent (timings mot à mot). La VO étant plus longue, rallonger les plans en puisant dans la suite du rush (pas de freeze, pas de ralenti visible). Si un rush est trop court, prendre un plan existant du même concept.

### C / D / E. Persos qui parlent (HeyGen)
`create_video_translation` sur l'A-roll propre :
- `outputLanguages` : **une seule langue**, celle du SRT du job (nom du tableau des langues : `Italian`, `English (UK)`, `Spanish (Spain)`, `German (Germany)`, tous vérifiés disponibles sur le plan le 21/12), `mode: "precision"`
- `srt` = script cible minuté (étape 3), `srtRole: "output"`
- `speakerNum` = nombre de persos qui parlent
- **`enableDynamicDuration: false`** (la durée reste celle du FR, donc les cuts ne bougent pas), `keepTheSameFormat: true`
- `brandGlossaryId` : le glossaire `Lynae {LANG}` de la langue (étape 3)
- **Un job par réplique et par langue** (validé au benchmark V2 du 16/12) : chaque fenêtre de parole de la carte 2b est découpée en petit clip (de la fenêtre de parole exacte, pas plus), uploadé une fois, puis un SRT d'une seule réplique par langue. Tous les jobs partent ensemble dans `create_video_translation_batch` (100 jobs max par batch). Résultat : la parole ne déborde jamais d'une réplique sur la suivante, la durée de sortie est identique à l'image près, et HeyGen ne facture que les fenêtres parlées (6 crédits au lieu de 16 pour la même vidéo).
- Uploads : `create_asset_upload_batch` (mp4 en `video/mp4`, SRT en **`application/x-subrip`**, `text/plain` est refusé), PUT avec `curl` en parallèle (8 à la fois), puis `complete_asset_batch`. Copier les signatures d'URL par script, jamais à la main (deux 403 au V2 à cause d'une signature recopiée de travers).
- Suivi : un seul `bulk_video_translation_statuses` pour noter les `video_id`, puis télécharger en boucle sur `https://resource2.heygen.ai/video_translate/{video_id}/original.mp4` (200 + fichier > 100 Ko = prêt). Environ 7 min pour 25 répliques.
- À réception : remettre chaque clip au nombre d'images exact de sa source (24 i/s, `tpad` + `-frames:v`, audio `apad,atrim`), en .mov pcm.

Type E (Pixar, drama), en plus : vérifier que chaque perso garde sa voix et que les plans muets restent muets. Si le lip sync HeyGen reste faible sur un plan stylisé après une relance, régénérer **ce plan seul** dans la langue cible **avec le moteur d'origine du plan** (Omni 1.2 pour une prod Omni, Muse pour une prod Muse avec la voix du perso dans la langue cible en @Audio), même référence perso, même prompt, voix émotionnelle native, puis le réinsérer.

### F. Perso stylisé sur voix Flora
Générer la voix cible comme en A, puis `create_lipsync` (vidéo source + audio cible, mode precision).

### B. Chanson
Victor refait la chanson dans la langue dans Suno, et le clip est recalé dessus. HeyGen sur la chanson d'origine n'a été qu'un test : ne pas le livrer.

### Éléments à l'écran : Genjutsu Lite, seulement pour les éléments clés de l'étape 2c
Par défaut, un élément FR intégré à l'image **reste en français** (règle 80/20). Genjutsu Lite ne sert que pour les rares éléments clés retenus à l'étape 2c. Un élément FR ne justifie **jamais** de régénérer un clip validé : on édite le clip avec Genjutsu Lite, ce qui garde la voix, le jeu et le lip sync validés. Pas de correction « à la main » au montage (incrustation, flou).
1. **Référence** : 1 ou 2 images de l'élément dans la langue cible. Les faire en éditant une image extraite du clip source (`nano_banana_pro`, 2k, « Keep image 1 exactly… change only the text on the … ») puis relire le texte lettre par lettre. Choisir une formule naturelle dans la langue cible (ex. « poudre de perlimpinpin » → « solo acqua fresca »).
2. **Source** : uniquement les passages où l'élément est visible dans le montage final (pas les blancs coupés ni les passages cachés par un insert plein écran). Genjutsu Lite demande 4 à 30 s : coller bout à bout les clips plus courts, puis recouper. Les débuts et fins de passage tombent sur des coupes du montage, pour que le raccord FR / édité ne se voie jamais.
3. **Génération** : `hf_mult_replace_object_flash`, 720p, `video_references` = le passage source, `image_references` = la ou les références. Prompt : remplacer l'objet par celui de la référence (même place, taille, lumière, mouvement de caméra), texte exact entre guillemets, « keep the person, face, mouth movements, hands, bottle and everything else exactly as in the source video ». Coût ≈ 2,4 crédits/s, soit ≈ 0,12 €/s.
4. **Recalage obligatoire à réception** : la sortie a la même durée et le même son, mais l'image arrive **2 images en retard** sur le son et **~5 % plus sombre**. Décaler l'image de 2 images (`trim=start_frame=2`, `tpad=stop_mode=clone:stop=2`), remettre le son d'origine, égaliser la lumière sur la luminance moyenne de la source (`lutyuv=y=val*ratio`). Vérifier ensuite le décalage (meilleur alignement à 0 image) et la luminance.
5. **Remplacement** : le clip édité remplace le clip FR sous le même nom, **avant** le doublage HeyGen (HeyGen part donc de l'image corrigée). Le montage est recalculé comme en FR : mêmes coupes, même vitesse, mêmes b-rolls, accrochés aux mots de la nouvelle voix.
6. **Contrôle** : texte relu lettre par lettre sur plusieurs images, visage, mains et flacon identiques au FR, aucun flash aux raccords.

Benchmarks du 16/12 : bocaux naturo (3 × 5 s) et affiche rouge du hook d'Anne (7 s) traduits sans faute, scène, voix et gestes intacts, cheveux devant l'affiche propres. ≈ 0,60 € pour 5 s.

### Régénérer (frame de départ + vidéo) : exceptionnel, en prévenant Victor
On ne refait **aucun** plan qui n'est pas indispensable. Un plan « très français » (pharmacie, bus, rue, affiches, journal TV en b-roll…) **reste tel quel**. Seuls cas :
1. **Le lip sync HeyGen ne tient pas** sur une réplique : régénérer **cette réplique seule** dans la langue cible, avec le moteur d'origine du plan (voir « Winners déjà produits »).
2. **Un élément clé de hook** (étape 2c) que **Genjutsu rate deux fois** : refaire ce passage seul. Frame 1080 (jamais 4K) + même modèle que le plan d'origine.
3. **Le plan contredit la voix cible** au point de rendre le hook incompréhensible (rarissime) : le signaler à Victor avant toute génération.

Tout ça en parallèle des jobs HeyGen. Réutiliser le cashback Higgsfield quand c'est possible.

## 4bis. Durées qui changent (crucial, surtout sur les vidéos longues et les chansons)

La nouvelle voix rend certaines phrases plus longues, d'autres plus courtes. Les visuels doivent toujours tomber sur le bon mot.
- Construire une **table de correspondance FR → cible, phrase par phrase** : début, fin et mot d'ancrage de chaque phrase dans les deux langues (timings mot à mot).
- Chaque plan est rattaché à sa phrase ou à son mot d'ancrage, pas à un timecode fixe. Au remontage, il démarre là où son ancrage tombe dans la version cible.
- Phrase plus longue : rallonger le plan avec la suite du rush, ou ajouter un plan existant du même passage. Jamais de freeze, jamais de ralenti visible.
- Phrase plus courte : couper le plan plus tôt, sans supprimer un moment clé (action, révélation, produit).
- Chansons : caler chaque plan sur la ligne de paroles correspondante de la nouvelle version Suno (début de ligne et temps forts du beat), ligne par ligne, sur toute la durée.
- HeyGen (persos qui parlent) : la durée est verrouillée (`enableDynamicDuration: false`) et le script est resserré à l'étape 3, donc les cuts ne bougent pas. S'il reste un écart au contrôle, le corriger au montage avec la même règle d'ancrage.
- Contrôle final : pour chaque plan, son mot d'ancrage tombe dans le plan à ±0,2 s.

## 5. Remontage

- Mêmes cuts, mêmes b-rolls et inserts que le montage FR validé. Remplacer les plans refaits. Remettre le stem musique + SFX (HeyGen retire les SFX) avec la voix un peu au-dessus.
- **Sous-titres** : si la version FR livrée en a, la version cible en a aussi, dans la langue cible. Ils sont construits sur la transcription mot à mot de la nouvelle voix, donc parfaitement calés sur l'audio cible (jamais les timings FR). Même style, même position, même découpage en lignes courtes et même rythme que le FR. Orthographe et accents vérifiés (è, à, ù, apostrophes). Lynae reste « Lynae ». Si la version FR est livrée sans sous-titres, la cible aussi.
- **Cartons, badges, boutons, CTA ajoutés au montage** : mêmes positions, animations et timings que le FR (recalés sur le mot d'ancrage), texte traduit. Si la traduction est plus longue, adapter la taille ou le retour à la ligne pour que ça reste lisible sans masquer le visuel.
- **Allemand** : un seul mot composé peut dépasser 640 px à lui seul. Dans ce cas, réduire la taille de ce bloc uniquement (jamais couper le mot en deux).
- **Sous-titres toujours dans le cadre** : la largeur de chaque bloc est mesurée en pixels (police réelle, ex. Instrument Serif 74 avec ScaleX 0,92, mot clé en 104, + 8 px de contour) et un bloc qui dépasse **640 px** (sur 720) est coupé plus tôt. En italien, les blocs de 4 mots du FR débordaient sur les côtés (retour de Victor du 16/12). Contrôle : largeur max affichée à chaque rendu.
- Sous-titres calés réplique par réplique sur les mots de chaque clip, fin de bloc bornée à la fin du dernier mot + 0,6 s et à la fin du clip : aucun chevauchement.
- Fournir aussi le `.srt` cible à part, pour que Victor puisse retoucher dans CapCut.
- Chaque hook est livré séparément, calé sur la voix, prêt à superposer au body.

## 6. Contrôles automatiques avant tout envoi

Tout doit passer. Sinon, corriger et relancer seul :
1. **Texte** : la transcription de la cible = le script cible, mot pour mot (Lynae compris).
2. **Synchro** : les fenêtres de parole de la cible collent à celles du FR à ±0,3 s, et aucun son pendant un plan marqué muet.
3. **Voix** : chaque fenêtre a la voix du bon perso (hauteur cohérente avec le FR), sans accent étranger.
4. **Lip sync** : planche d'images toutes les 2 s sur les plans parlés, pas de bouche figée ni de visage déformé.
5. **Montage** : aucun mot coupé au début ou à la fin, pas de faux raccord d'une fraction de seconde, durée de chaque hook conforme.
6. **Image** : les éléments clés retenus à l'étape 2c sont dans la langue cible ; les éléments secondaires restés en français sont **normaux** et ne sont pas une erreur. Seuls les éléments listés ont changé par rapport au FR, et les passages Genjutsu sont recalés (0 image de décalage, même luminance).
7. **Sous-titres et textes** : chaque sous-titre correspond mot pour mot à ce que dit la voix au même moment, avec un décalage de 0,15 s au plus. Aucune faute ni mot français oublié dans les sous-titres, cartons, badges et CTA (contrôler image par image aux moments où du texte apparaît).

## 7. Livraison

- Qualité d'origine (jamais recompressé), même nomenclature que le FR avec le suffixe de la langue (ex. `HOOK_1_{TITRE}_IT.mp4`, `HOOK_1_{TITRE}_DE.mp4`).
- **Arborescence**, identique pour toutes les vidéos :
  ```
  {NOM_VIDEO}/
    IT/  BODY_{NOM_VIDEO}_IT.mp4, HOOK_1…n_{NOM_VIDEO}_IT.mp4, SRT/
    EN/  …_EN.mp4, SRT/
    ES/  …_ES.mp4, SRT/
    DE/  …_DE.mp4, SRT/
  ```
- **Zips** : un zip par vidéo `{NOM_VIDEO}.zip` contenant cette arborescence s'il fait ≤ 380 Mio (limite d'envoi 400 Mio). Sinon, un zip par langue `{NOM_VIDEO}_{LANG}.zip`, avec la même arborescence à l'intérieur : une fois dézippés au même endroit, ils se rangent tout seuls dans le dossier de la vidéo.
- Une planche de preview FR / IT côte à côte, visionnable dans le chat.
- **Récap obligatoire** :
  - durée réelle, de l'heure de début à l'envoi du zip ;
  - coût exact en euros : crédits HeyGen consommés (solde avant/après) × prix du crédit selon l'abonnement Pro ; Flora = somme des `charged_cost` en $ convertie en € ; Higgsfield = crédits consommés (solde du workspace avant/après) × prix du crédit selon l'abonnement ;
  - prix utilisés : HeyGen Pro 99 $/mois pour 1000 crédits, soit ≈ 0,085 € le crédit ; Higgsfield ≈ 0,05 € le crédit (« 1 € les 20 », estimation de Victor du 16/12). Toujours parler en €, jamais en crédits. Annoncer chaque hypothèse dans le récap ;
  - coût par vidéo, **par langue** et total ;
  - en mode autonome : la liste des vidéos mises de côté (chansons, sources introuvables), des scripts traduits par Claude avec leur rétro-traduction, et des points à vérifier.

## Retours (journal)

- 16/12 benchmark IT : texte mot pour mot sur les 4 vidéos à script imposé. Premier drama Jade décalé à cause de fenêtres de parole prises dans les segments Whisper, d'où l'étape 2b. Réglé par un minutage sur `silencedetect` + `enableDynamicDuration: false`.
- Coût observé : 10 crédits HeyGen pour 4 vidéos de 20 s en Precision ; voix Flora v3 à 0,121 $.
- 16/12 « De ça à ça » (réaliste, 1 voix, 5 hooks + body, 25 répliques) : V1 (un job pour le body entier) = 34 min, 16 crédits HeyGen, parole déplacée entre répliques à recaler, coupes décalées d'1-2 images, sous-titres qui sortaient du cadre. V2 (un job par réplique, largeur en pixels, élisions recollées) = 24 min sans les plans à refaire, 6 crédits HeyGen ≈ 0,51 €, 0 débordement de parole, 0 flash, 0 chevauchement, sous-titres ≤ 612 px. Validée par Victor (« c'est top »).
- Ne pas modifier la prod FR pour faciliter la traduction (ex. moins de texte FR à l'image) : on corrige les éléments concernés sur les clips validés, c'est ce qui garde l'énergie de la vidéo (Victor, 16/12).
- 16/12 « Naturo, la pipette et les 3 zones » (réaliste, 5 hooks + body) : les étiquettes FR des bocaux et la boîte Levothyrox ont été corrigées en **régénérant** frames + 25 répliques Omni + gros plans Kling : 34 € et voix validée perdue. Victor : « juste à cause d'étiquettes, ça coûte une couille ». Même vidéo avec Genjutsu Lite sur les passages visibles + doublage HeyGen ≈ 16 €. D'où la règle « Genjutsu par défaut, régénération seulement dans les 4 cas ».
- 20/12 : les nouvelles vidéos oneshot intègrent la traduction (question « FR seul ou 4 langues » au début, annexe G de `oneshot`). Ce skill garde les winners, toujours traduits avec le process de leur création.
- 20/12 : passage à **4 langues** (IT, EN UK, ES, DE) pour viser Italie, UK, Espagne, Allemagne. Toute nouvelle vidéo FR passera par ce skill dans les 4 langues. Lancement : ~60 winners × 4 langues, 1 à 5 hooks par vidéo. À surveiller : crédits HeyGen (≈ 6 crédits par vidéo et par langue pour une réaliste, soit ≈ 1 400 crédits pour le lancement, au-dessus des 1 000 crédits/mois du Pro).
- 19/12 : passage en mode **80/20 pour envoyer du volume** (Victor). On ne refait plus les plans non nécessaires : le bus et les affiches corrigés au Genjutsu sur une vidéo précédente ne seraient plus refaits. Seuls changent les textes clés : hooks, sous-titres, textes affichés au montage, badges. Le secondaire peut rester en français. Plus d'audit culturel ni de validation préalable pour les petites corrections.
- 21/12 : relecture du skill. Mode autonome par défaut (« traduction » suffit, plus aucune question). Un job HeyGen par réplique **et par langue** (un job n'a qu'un SRT), 100 jobs max par batch. Glossaires `Lynae {LANG}` réutilisés au lieu d'être recréés. Mots de Victor jamais resserrés.
- 16/12 : sur un clip HeyGen d'un seul mot (« Sì »), HeyGen a ajouté un 2e « Sì » audio sans bouger la bouche. Contrôler chaque clip court à la transcription et couper le son en trop.