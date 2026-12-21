# Les 4 langues : IT, EN UK, ES, DE

Objectif : les 4 langues livrées **≈ 15 min par langue après la validation automatique du FR**, parce que tout ce qui peut l'être est préparé pendant la prod FR. **Règle 80/20** : on traduit ce que le spectateur entend et lit, on ne refait rien qui n'est pas vraiment nécessaire.

## 1. Les langues

| Code | Marché | HeyGen `outputLanguages` | Longueur vs FR | Voix off (Flora) | Attention |
|---|---|---|---|---|---|
| IT | Italie | `Italian` | ≈ +20 % | Aida `QttbagfgqUCm9K0VgUyT` (femme, pub) | élisions à recoller (§ 5), è à ù |
| EN | Royaume-Uni | `English (UK)` | ≈ −10 % | voix britannique native à choisir au premier usage | orthographe britannique (colour, -ise), pas d'américanismes |
| ES | Espagne | `Spanish (Spain)` | ≈ +20-25 % | voix castillane (pas latino) à choisir au premier usage | ¿ ¡ ñ, tutoiement / vouvoiement comme le ton FR |
| DE | Allemagne | `German (Germany)` | ≈ +30 % | voix allemande native à choisir au premier usage | mots composés très longs (sous-titres), ä ö ü ß, « du » grand public |

Première voix d'un profil dans une langue : 3 propositions Flora natives, choix par `voix.py choisir --lang it|en|es|de` (comme en FR, references/casting-voix.md), notée dans la bibliothèque (langue → profil → voix) et dans `a_verifier` (« voix DE nouvelle : à écouter »).

## 2. Ce qui est traduit, ce qui reste

- **Toujours traduit** : la voix (voix off, répliques, chanson), les **sous-titres**, la cartouche du hook, les **textes ajoutés au montage** (cartons, badges, boutons, CTA), et les 0 à 2 éléments à l'image **au cœur d'un hook**.
- **Laissé en français, et c'est normal** : tout le reste de ce qui est dans l'image (affiches et enseignes de décor, étiquettes en arrière-plan, écrans secondaires, éléments culturels). Dans le doute, on ne corrige pas.
- **Le flacon n'est jamais modifié.**
- **Aucun plan refait**, sauf les cas du § 4.4.
- Ne jamais modifier la prod FR pour faciliter la traduction.

Un élément à l'image n'est corrigé que s'il est **à la fois** au cœur du message (souvent dans un hook : la voix en parle, l'accroche repose dessus) **et** bien lisible (gros, net, assez longtemps). En pratique 0 à 2 par vidéo, souvent 0. Ils sont repérés pendant la QA des clips FR et notés dans le manifeste.

## 3. Pendant la prod FR (rien n'attend)

1. **Textes** : verbatims fournis (`verbatims`) repris mot pour mot, sans reformuler. Absents : le skill traduit (naturel, publicitaire, langue du marché), et met la rétro-traduction FR dans `hypotheses`. Une réplique qui déborde de sa fenêtre de plus de 15 % à débit naturel : la resserrer (sens, mots-clés et chiffres gardés) ; un verbatim imposé n'est jamais resserré : on rallonge le plan au montage.
2. **Ancres** de `prod_{LANG}.json` écrites dans chaque langue à ce moment-là.
3. **Voix off** : générées sur Flora **pendant la file vidéo FR** avec la voix de la langue (§ 1), puis `montage.py prod_{LANG}.json transcribe` en arrière-plan.
4. **Chanson** : les pistes Suno de chaque langue viennent de l'appelant (`audio_langues`). Transcrire dès réception. **Une langue sans piste n'est pas produite** : le dire dans le rapport, sans bloquer les autres.
5. **Plans parlés (Muse)** : préparer la carte de parole (§ 5) dès que les clips sont retenus : ils sont déjà propres (pas de sous-titres, pas de musique).
6. **Glossaire HeyGen** par langue, créé une fois (`create_brand_glossary`) : « Lynae » jamais traduit (prononcé « Lynaé »), noms des plantes, « lymphe » ; id noté dans la bibliothèque.

## 4. Après la validation FR, par type de plan

| À l'écran | Par langue |
|---|---|
| Plans muets (Happy Wan, MAGI-2) | **rien** : les mêmes clips |
| Voix off, chanson | nouvelle piste ; `prod_{LANG}.json` (references/montage.md) ; `montage.py` recale chaque plan sur les mots de la nouvelle piste |
| Plans parlés (Muse) | HeyGen, une réplique par job (§ 4.1) ; clips doublés dans `clips_{LANG}/` sous le même nom |
| Texte clé à l'image (0 à 2) | Genjutsu Lite (§ 4.2) |
| Flacon | jamais modifié |

### 4.1 HeyGen : une réplique par job

1. Chaque fenêtre de parole de la carte (§ 5) est découpée en petit clip (la fenêtre exacte, pas plus), avec son SRT d'une seule réplique (texte cible minuté).
2. Uploads : `create_asset_upload_batch` (mp4 en `video/mp4`, SRT en **`application/x-subrip`** : `text/plain` est refusé), PUT avec `curl` (8 en parallèle, signatures d'URL copiées par script, jamais à la main), `complete_asset_batch`.
3. `create_video_translation_batch` pour toutes les répliques et toutes les langues, avec **un job par réplique et par langue** (un job n'a qu'un SRT : mettre plusieurs langues dans un job leur donnerait le même script) ; 100 jobs max par batch, sinon 2 ou 3 batchs à la suite. Chaque job : `outputLanguages` = la seule langue de son SRT, `mode: "precision"`, `srt` + `srtRole: "output"`, `speakerNum: 1`, **`enableDynamicDuration: false`**, `keepTheSameFormat: true`, `brandGlossaryId` de la langue.
4. Suivi : un `bulk_video_translation_statuses` pour noter les `video_id`, puis télécharger en boucle `https://resource2.heygen.ai/video_translate/{video_id}/original.mp4` (200 et fichier > 100 Ko = prêt). ≈ 7 min pour 25 répliques.
5. À réception : remettre chaque clip au nombre d'images exact de sa source (24 i/s, `tpad` + `-frames:v`, son `apad,atrim`), puis le replacer dans le clip d'origine à la place de la fenêtre doublée.
6. Clip d'un seul mot : HeyGen ajoute parfois un mot sans bouger la bouche (« Sì » doublé) : transcrire chaque clip court et couper le son en trop.

### 4.2 Genjutsu Lite : un texte clé

1. **Référence** : l'élément dans la langue cible, fait en éditant une image extraite du clip (`nano_banana_pro` 2k, `Keep image 1 exactly… change only the text on the …`), texte relu lettre par lettre. Formule naturelle dans la langue (« poudre de perlimpinpin » → « solo acqua fresca »).
2. **Source** : seulement les passages où l'élément est visible dans le montage final, 4 à 30 s (coller bout à bout les plus courts, recouper ensuite) ; débuts et fins sur des coupes du montage.
3. **Génération** : `hf_mult_replace_object_flash`, 720p, `video_references` = passage, `image_references` = référence ; prompt : remplacer l'objet par celui de la référence (même place, taille, lumière, mouvement de caméra), texte exact entre guillemets, `keep the person, face, mouth movements, hands, bottle and everything else exactly as in the source video`.
4. **Recalage obligatoire** : l'image arrive 2 images en retard et ~5 % plus sombre. Décaler (`trim=start_frame=2`, `tpad=stop_mode=clone:stop=2`), remettre le son d'origine, égaliser la luminance (`lutyuv=y=val*ratio`). Vérifier : 0 image de décalage, même luminance.
5. Le clip corrigé remplace le clip FR sous le même nom, **avant** le doublage HeyGen.

### 4.3 Sous-titres et textes

- Construits sur la transcription mot à mot de la nouvelle voix (jamais les timings FR) ; même style, même position, même rythme que le FR.
- Dans le cadre : `montage.py` réduit seul la taille d'un bloc dont un mot dépasse la largeur utile (mot composé allemand) ; un bloc de plusieurs mots passe sur deux lignes comme en FR.
- Aucune faute, aucun mot français oublié dans les sous-titres, cartouches, cartons et CTA.

### 4.4 Régénérer : seulement dans ces cas

1. **Lip sync HeyGen qui ne tient pas** sur une réplique après une relance : refaire **cette réplique seule** en Muse, même référence perso, même prompt, voix du perso dans la langue cible en `@Audio` (extrait Flora natif proche de sa voix FR).
2. **Élément clé de hook que Genjutsu rate deux fois** : refaire ce passage seul avec le moteur d'origine du plan.
3. **Plan qui contredit la voix cible** au point de rendre le hook incompréhensible (rarissime).

## 5. Carte de parole (ce qui empêche les décalages)

Pour chaque clip parlé et chaque piste :
1. Transcription mot à mot avec les temps (faster-whisper, `word_timestamps=True`). Langue cible : **recoller les élisions** (`dall'`, `l'`, `un'` + mot suivant) en un seul mot, sinon ancres et fins de sous-titres se décalent.
2. Fenêtres de parole réelles par `silencedetect` (−32 dB, 0,25 s). **Jamais les segments Whisper pour le minutage** : ils avalent les silences.
3. Qui parle dans chaque fenêtre (hauteur de voix + plan à l'image) ; les plans muets restent muets.

Contrôle d'ancrage final : pour chaque plan, son mot d'ancrage tombe dans le plan à ± 0,2 s. Phrase plus longue que le FR : le plan s'allonge avec la suite du clip (jamais de freeze ni de ralenti visible) ; plus courte : il se coupe plus tôt sans supprimer un moment clé.

## 6. Contrôles avant livraison de chaque langue

1. **Texte** : transcription de la voix cible = script cible, mot pour mot (Lynae compris).
2. **Synchro** : fenêtres de parole cible = fenêtres FR à ± 0,3 s ; aucun son pendant un plan muet.
3. **Voix** : chaque fenêtre a la voix du bon perso (hauteur cohérente avec le FR), sans accent étranger.
4. **Lip sync** : planche toutes les 2 s sur les plans parlés ; pas de bouche figée ni de visage déformé.
5. **Montage** : aucun mot coupé au début ou à la fin, pas de faux raccord, durée de chaque hook conforme.
6. **Image** : les éléments clés sont dans la langue cible ; les éléments secondaires restés en français sont normaux.
7. **Sous-titres et textes** : chaque sous-titre = ce que dit la voix au même moment (décalage ≤ 0,15 s), sans faute ni mot français oublié.

## 7. Livraison

- Chaque langue est montée, contrôlée et rendue **dès qu'elle est prête**, sans attendre les autres ; une seule langue rend à la fois.
- `montage.py prod_IT.json deliver "{TITRE}_IT"` → `{TITRE}_IT/HOOK_{n}_{TITRE}_IT.mp4` + SRT, un zip par langue ≤ 380 Mio.
- Dans le rapport : coût par langue (Flora, HeyGen, Higgsfield) et points à écouter (voix nouvelle, traductions faites par le skill).

## 8. Prod faite hors de ce skill (winners plus anciens)

Mode `traduction` sur une vidéo qui n'a pas de manifeste Workflow Victor :
1. **Retrouver le process d'origine** avant toute génération (archive `SOURCES_{TITRE}/` si elle existe, projet Higgsfield de la prod, champ de contexte) : moteur de chaque plan (Kling 3/4, Omni 1.2, Seedance, Muse, Happy Wan…), voix, réglages de montage. Le noter dans `hypotheses`.
2. Toute régénération (§ 4.4) se fait **avec le moteur et les réglages du plan d'origine**, même si ce moteur ne sert plus aux nouvelles prods : un plan Omni se refait en Omni, un plan Kling en Kling.
3. Le montage d'origine (coupes, b-rolls, transitions, style des sous-titres) est repris tel quel ; seuls la voix, les sous-titres, les textes du montage et les 0 à 2 éléments clés changent.
4. Sources propres introuvables (sans sous-titres incrustés) : reconstruire depuis les clips Higgsfield et les réglages, en vérifiant le résultat contre la version FR livrée. **Jamais traduire un export final qui a des sous-titres incrustés** : les textes FR resteraient à l'image.
5. Process introuvable : prendre le plus probable d'après les clips et le signaler.
