# Moteurs, outils, prix

État au 20/12/2026. Prix en crédits Higgsfield (≈ 0,05 € le crédit). Un moteur ou un prix qui a changé se vérifie avec `models_explore` (`get`) et `estimate_video_cost` / `estimate_image_cost` avant de lancer, et se note dans le journal.

## Routage : quel moteur pour quel plan

| Le plan | Moteur |
|---|---|
| Quelqu'un **parle à l'écran** (bouche visible qui dit une réplique) | **Muse Video 2** `muse_video_2_0` |
| Un perso **chante** une ligne de la chanson à l'écran | Muse, passage de la piste en @Audio (non testé : essai de 4 s d'abord) |
| **Personne ne parle** : chanson, visuels de voix off, inserts, b-roll, réactions muettes, plans d'ambiance | **Happy Wan 720p** `happy_wan` |
| Plan muet que Happy Wan a raté deux fois (étiquette floue en mouvement, décor qui dérive, accessoire perdu) | **MAGI-2** `magi_2` |
| Image : frame, rendu solo, vue de lieu, flacon stylisé, objet | `nano_banana_2` 2k |
| Image avec **texte lisible** (étiquette, écran, chiffres, pancarte) | `gpt_image_2_6` (qualité `high`) ; sinon `nano_banana_pro` 2k |
| Édition d'image délicate (garder tout sauf un détail, visage d'une vraie photo) | `nano_banana_pro` 2k ou `seedream_5_5` |
| Texte français d'un élément clé à traduire sur un clip validé | **Genjutsu Lite** `hf_mult_replace_object_flash` |
| Voix off, extraits de voix des persos | **Flora** (jamais le connecteur ElevenLabs direct) |
| Répliques à doubler dans une autre langue | **HeyGen** `create_video_translation` (references/traduction.md) |

Kling 3/4, Gemini Omni 1.2 et Seedance ne servent plus aux nouvelles prods. Ils restent le moteur d'origine de vieux winners : une reprise ou une traduction d'un de ces winners garde son moteur d'origine (references/traduction.md).

## Muse Video 2 (plans parlés)

- `model: muse_video_2_0`, `mode: generate`, `aspect_ratio: 9:16`, `duration` 4 à 30 (entier). Sortie 720p, 24 i/s, **son généré** (voix, bruitages, ambiance).
- Médias : `image_references` (20 max), `video_references` (5 max, 4 s minimum chacune, 30 s au total), `audio_references` (5 max). Dans le prompt : `@Image1`, `@Image2`…, `@Audio1`… dans l'ordre de passage. **Toujours dire ce qu'apporte chaque @** (rôle de chaque référence).
- **Pas de `start_image`.** Frame de départ = `@Image1` + `The video opens exactly on @Image1`.
- **Voix copiée depuis un extrait** : `in the voice from @Audio1 (same timbre, age and warmth)`. Muse lit les 30 premières secondes ; 12 à 15 s suffisent. Toujours écrire la réplique : sans texte, le perso peut répéter les mots de l'extrait.
- Autres modes : `video_edit` (modifier un clip existant, une seule vidéo en référence) et `video_extend` (prolonger) : **non testés chez nous**, seulement en dernier recours (références/qa.md, échelle de reprises).
- **Prix : 1 crédit/s pendant la promo** (vérifié le 20/12, annoncée jusqu'au 22/12) ; **2,75 crédits/s annoncés ensuite** (≈ 0,14 €/s), à vérifier par `estimate_video_cost` après le 22/12 (`couts.py` passe seul à 2,75 après cette date ; corriger avec `--tarif muse=…` si le prix réel diffère).
- Rendu : ~2 min pour 8 s, ~3 min pour 10 s.
- Débit de parole : **≈ 2,5 mots/s, 20 mots au plus par clip** ; au-delà, deux clips.

## Happy Wan (plans muets, moteur par défaut)

- `model: happy_wan`, `mode: generate`, **`resolution: 720p`**, `aspect_ratio: 9:16`, `duration` 2 à 45 (entier), `generate_audio: false`.
- Médias : `start_image`, `end_image`, `image_references` (50 max), `video_references` (10 max, 45 s au total), `audio_references` (10 max). **`start_image` / `end_image` ne se combinent pas avec des références** : un plan à frame de départ ne reçoit rien d'autre, la frame porte tout (persos, flacon, décor justes).
- **Prix : 2 crédits/s en 720p** (≈ 0,10 €/s ; 1080p : 4/s). `generate_audio: false` ne baisse pas le prix, mais le son des plans muets ne sert pas au montage.
- Ajoute parfois une musique : toujours écrire `No music`.
- Rendu : **~6 min pour 8 s**, le plus lent : lancer les plans muets en premier.
- Banc d'essai du 20/12 : étiquette lisible mais un peu floue en mouvement, décor un peu moins fidèle que MAGI-2. Flacon en gros plan : caméra quasi fixe, ou frame de départ.

## MAGI-2 (secours des plans muets)

- `model: magi_2`, 4 à 30 s, **1080p seulement**, 25 i/s, **2,5 crédits/s**. `start_image`, `end_image`, `image_references` (10), `seed`, `enhance_prompt: false`.
- Le décor le mieux respecté au banc d'essai. Jamais pour faire parler (non-anglais difficile). Perd parfois les accessoires et ajoute du son : les écrire dans le prompt, `Silent. Nobody speaks.`

## Images

- **`nano_banana_2`**, `resolution: 2k`, `aspect_ratio: 9:16` (frames), `16:9` (vues de lieux, résolution `4k`), `1:1` ou `3:4` (rendus solo, planches). ≈ 2 crédits l'image. Références : `image_references` (job ids ou media ids). Échecs intermittents sur les décors : relancer, ça repasse.
- **`gpt_image_2_6`** (`quality: high`, `resolution: 2k`) : le meilleur sur un texte lisible (étiquette, écran, chiffres). ≈ 2 crédits.
- **`nano_banana_pro`** 2k : éditions difficiles, texte. ≈ 2 crédits.
- Plan risqué en image : lancer le même prompt sur deux modèles (`nano_banana_2` et `gpt_image_2_6`) et garder la meilleure ; c'est ce que faisait la prod humaine.
- Lots : `generate_image_batch` (12 par lot), `folder_id` du projet sur chaque génération.

## Flora (voix)

- `flora_create_generations` avec un modèle audio (`flora_list_models`, type `audio`). Vus le 20/12 :
  - **Eleven v4** `t2a-elevenlabs-v4-t2a` : `voice_id` ElevenLabs + `stability` 0,35-0,45 (plus expressif) ;
  - **ElevenLabs v3** `t2a-elevenlabs-tts-v3` : indications de jeu entre crochets (`[laughs]`, `[whispers]`) ; vérifier qu'elles sont jouées et pas lues ;
  - Multilingual v2 `t2a-elevenlabs-tts` ;
  - **Gemini 3.1 Flash TTS** `t2a-gemini-3-1-flash-tts`, `language_code: fr-FR` (voix F : Gacrux, Sulafat, Kore, Aoede, Leda ; H : Charon, Algieba, Iapetus, Orus) ; mêmes voix dans les autres langues avec le bon `language_code`.
- Un `voice_id` inconnu de Flora est refusé : reprendre une voix de la bibliothèque (references/marque-lynae.md) ou une voix Gemini.
- Prix ≈ 0,12 $ par génération (v3). Le coût réel est dans `charged_cost` (en $) : le reporter dans `couts.py ajoute flora_usd=…`.
- Télécharger les audios depuis `media.flora.ai` ; pour Higgsfield : `media_import_url` (url Flora) → `media_id`.
- Voix off : **×1,15 à ×1,17** (`atempo`), blancs de plus de 0,35 s raccourcis, jamais un mot coupé. Découper le texte en morceaux de 450 caractères au plus, coupés aux fins de phrase.

## HeyGen (doublage des répliques)

- `create_video_translation_batch`, un job par réplique **et par langue** (un job n'a qu'un SRT, donc une seule langue dans `outputLanguages`), tous dans le même batch (100 jobs max, sinon plusieurs batchs), `enableDynamicDuration: false`, `mode: precision`. Détails : references/traduction.md.
- ≈ 0,085 € le crédit (Pro 99 $ / 1000 crédits) ; ≈ 6 crédits par vidéo réaliste de 2 min et par langue. Solde : `get_current_user` avant et après.

## Genjutsu Lite (texte d'un élément clé)

- `hf_mult_replace_object_flash`, 720p, `video_references` = le passage (4 à 30 s), `image_references` = l'élément dans la langue cible. ≈ 2,4 crédits/s. Sortie 2 images en retard et ~5 % plus sombre : recalage obligatoire (references/traduction.md).

## Outils Higgsfield utilisés

| Besoin | Outil |
|---|---|
| Workspace, projet de la prod, dossier | `list_workspaces`, `create_project` (nom `WV-{CODE}`), `default_folder_id` → `folder_id` de chaque génération |
| Préférences de l'utilisateur | `get_memory` (une fois, au début) |
| Assets d'une prod passée | `list_projects`, `list_project_assets`, `get_project_asset_prompt`, `get_project_brief` |
| Manifeste lisible par les autres IA | `get_project_brief` puis `update_project_brief` (`replace_all`, `if_version`) ; `update_project` (`description`, 2000 caractères) pour une ligne de statut |
| Éléments de référence (flacon, persos) | `elements_search`, `elements_get` |
| Générer | `generate_image(_batch)`, `generate_video(_batch)` (12 par lot) |
| Attendre | `jobs_wait` (`timeout_seconds` ≤ 15, en boucle) |
| Prix | `estimate_image_cost`, `estimate_video_cost` ; solde : `balance` ou `workspace_credits` |
| Importer un média | `media_import_url` (url publique), sinon `media_upload` → `curl PUT` → `media_confirm` |
| Montrer à un humain | `show_generation_by_ids` (seulement si un humain suit la prod) |

Presets Higgsfield proposés à la place du prompt : refuser (`declined_preset_id`). Les placeholders `<<<id>>>` dans un prompt sont ignorés : passer les images en `image_references`.

## Coût d'une prod type

| Prod | Clips | Images | Estimation |
|---|---|---|---|
| Chanson 5 hooks + body (≈ 250 s de clips muets) | 500 crédits | ≈ 50 → 100 crédits | ≈ 30 € + reprises |
| Voix off 5 hooks + body (≈ 200 s muets + VO Flora) | 400 crédits | ≈ 40 → 80 crédits | ≈ 25 € + reprises |
| Réaliste UGC 5 hooks + body (≈ 120 s parlés Muse + 60 s b-roll) | 120 (promo) à 330 + 120 crédits | ≈ 20 → 40 crédits | ≈ 14 à 25 € + reprises |
| Drama 30 s (≈ 40 s Muse + 15 s muets) | 40 à 110 + 30 crédits | ≈ 30 → 60 crédits | ≈ 7 à 10 € + reprises |
| 4 langues | — | — | voix off : < 1 € ; répliques HeyGen : ≈ 0,5 € par langue ; Genjutsu : ≈ 0,6 € par élément |

Ordres de grandeur avant les premiers vrais tests : une chanson complète de 4 min (≈ 30 clips, 260 s) dépasse vite 40 €. Aucune limite n'est appliquée ; le coût réel de chaque prod est relevé (`couts.py etat`) pour corriger ces chiffres.
