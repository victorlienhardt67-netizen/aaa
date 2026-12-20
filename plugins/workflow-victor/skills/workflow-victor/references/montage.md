# Montage : `scripts/montage.py` et `prod.json`

Copier `scripts/montage.py` dans le dossier de prod. Dépendances : `pip install --break-system-packages faster-whisper soundfile librosa` si absents, `ffmpeg`, police Poppins (sinon la police par défaut d'ASS). La machine a peu de cœurs : **tout calcul se fait pendant la file vidéo**, jamais après.

## Commandes

```
python3 montage.py prod.json transcribe        # mots horodatés : pistes des versions (words_V.json) + clips parlés (words_clip_ID.json)
python3 montage.py prod.json timeline V        # découpe de la version V (plan, début, fin, durée)
python3 montage.py prod.json qa                # clips manquants, figés, sans parole, mots des répliques
python3 montage.py prod.json hooks OUT.mp4     # preview 360p des hooks à la suite
python3 montage.py prod.json build V OUT.mp4 [--subs] [--final]
python3 montage.py prod.json deliver TITRE     # toutes les versions en 720p + SRT + zip ≤ 380 Mio
```

Clips nommés `clips/{id}.mp4` (la prise retenue). Clip absent = carton gris dans la preview : jamais livré ainsi.

## Trois façons de monter une version

### 1. Sur une piste (chanson, voix off)

La version a une `audio` : les plans sont calés sur les mots de **sa** piste (ancres), jamais sur la timeline d'une autre version.

```json
{
 "fps": 24, "clips": "clips", "lang": "fr", "film_weave": false, "subs_xl": true, "burn_subs": true,
 "versions": {
  "1": {"audio": "pistes/V1.mp3",
        "hook": [["H1a", "il y a une raison"], ["H1b", "et ça peut vite"]],
        "hook_text": "Texte du hook 1, mot pour mot.",
        "caption": "CARTOUCHE DU HOOK 1"}
 },
 "body": [["V02a", "quelle est la meilleure"], ["V02b", "le régime non"], ["V11", "@END:offre"]],
 "body_text": "Texte du body, mot pour mot.",
 "trans": {"V07a": "fadeblack"}, "head": {"V05": 0.3}, "fit": ["V09"], "speed": {"V02b": 1.5}
}
```

- **Ancre** = les 2 à 4 premiers mots chantés ou dits qui ouvrent le plan, nombres en lettres (`numbers` convertit les chiffres de la transcription ; `{}` hors français). `@END:mot` = le plan commence à la fin de ce mot. Ancre introuvable : le script s'arrête et la nomme ; corriger l'ancre d'après `words_V.json`.
- `fit` : clip gardé en entier (révélation), retimé sur la durée du plan. `speed` : clip accéléré (impact). Par défaut, un clip plus court que son plan voit sa partie animée ralentie, au plus à 0,75×.
- `head` : secondes coupées au début (une valeur pour tous les clips, ou par plan) : premières images parasites, planche de référence visible.
- `trans` : transition `xfade` à l'entrée du plan nommé (0,26 s). **Coupes franches par défaut** ; quelques transitions seulement là où elles servent (changement de monde, révélation produit, plan final).
- `film_weave` : grain et tremblement de pellicule ; `true` **seulement** pour un concept vintage (le défaut du script est `true` : toujours l'écrire).

### 2. Piste + répliques à l'écran (`voice`)

Dans une vidéo sur chanson ou voix off, un plan où un perso parle garde le son de son clip :

```json
"voice": {"V05": {"mode": "insert", "text": "Moi, j'ai essayé…"}, "H2b": "duck"},
"duck": 0.22, "voice_gain": 1.0
```

- `duck` (défaut sur chanson) : la piste continue, baissée à `duck` pendant la réplique, puis remonte en douceur ; l'ancre du plan est le mot de la piste où la réplique commence.
- `insert` (défaut sur voix off, vidéos mixtes) : la piste s'arrête à l'ancre du plan (souvent `@END:mot`) le temps de la réplique (fin de parole détectée dans le clip), puis reprend ; tout ce qui suit est décalé, sous-titres compris.
- Un plan `voice` n'est jamais accéléré ni ralenti. Le script prévient si une réplique est coupée (`duck` sur un plan trop court : passer en `insert` ou rallonger) ou si la dernière image est tenue.
- `text` (ou `lines`) : texte exact de la réplique, pour les sous-titres et le contrôle des mots.

### 3. Dialogue (drama, réaliste, persos qui se parlent)

Une version **sans `audio`** : les clips s'enchaînent, chacun recoupé sur sa parole (un souffle de 0,25 s avant la première syllabe, 0,35 s après la dernière) ; un plan muet dure la valeur donnée, sinon `mute_len`.

```json
{
 "fps": 24, "clips": "clips", "film_weave": false, "subs_xl": true, "burn_subs": false,
 "versions": {"1": {"hook": [["H1a", null], ["H1b", 2.0]], "caption": "CARTOUCHE"}},
 "body": [["D01", null], ["D02", null], ["D03", 3.0]],
 "lines": {"H1a": "Texte exact de la réplique.", "D01": "…", "D02": "…"},
 "bed": "pistes/nappe.mp3", "bed_volume": 0.12, "mute_len": 2.5
}
```

- Deuxième champ d'un plan : `null` = la durée de la parole ; un nombre = durée minimale d'un plan parlé, ou durée d'un plan muet.
- `lines` : texte de chaque réplique (sous-titres calés sur les mots du clip, contrôle des mots).
- `bed` : nappe musicale très basse sous les dialogues (facultative) ; sans `bed`, silence entre les répliques.

## Sous-titres et texte à l'écran

- `subs_xl: true` pour la cible 52 ans et plus : sous-titres Poppins 70 px blanc contour noir, blocs de 3 mots, cartouche du hook (`caption`) blanc sur fond noir en haut pendant le hook (validé le 16/11).
- Texte **du brief, mot pour mot**, calé sur les mots transcrits de la piste ou du clip ; les paroles de la piste ne s'affichent pas sous une réplique.
- `burn_subs: false` : aucun texte incrusté, sous-titres livrés en `.srt` seulement (toujours livrés dans `SRT/`).
- Aucun autre texte ajouté au montage sauf demande du brief (cartons, badges, CTA).

## Rendu et livraison

- `deliver "{TITRE}"` : `{TITRE}/HOOK_{n}_{TITRE}.mp4` + `{TITRE}/SRT/`, puis `{TITRE}.zip` sans compression. **720p natif, jamais d'upscale.** ~2 min par version de 2 min 40 sur 2 cœurs.
- Débit calculé pour que toutes les versions tiennent dans **un zip ≤ 380 Mio** (limite d'envoi 400 Mio) ; s'il dépasse quand même, deux zips plutôt qu'une qualité plus basse.
- Format `simple` : une seule version, fichier renommé `VIDEO_{TITRE}.mp4`.
- Drama et dialogue sans texte incrusté : livrer aussi les clips Higgsfield d'origine numérotés dans l'ordre (`CLIPS_{TITRE}/01_H1a.mp4`…), non recompressés.
- Lancer le rendu final **dès la validation automatique des previews**, en arrière-plan ; préparer les langues pendant ce temps.

## Langues

`prod_{LANG}.json` = copie de `prod.json` avec `lang` (`it`, `en`, `es`, `de`), `numbers: {}`, pistes de la langue, ancres et textes (`hook_text`, `body_text`, `caption`, `voice`/`lines`) traduits, **mêmes ids de plans**. Répliques doublées : `"clips": "clips_{LANG}"`, un dossier avec des liens vers les clips muets et les clips doublés sous le même nom. Voir references/traduction.md.

## Archive des sources (à chaque livraison)

`SOURCES_{TITRE}/` dans le dossier de sortie qui survit au conteneur (`/mnt/user-data/outputs` s'il existe, sinon `options.livraison`, sinon le dossier de travail) : `manifeste.json`, `prod*.json`, `jobs.tsv` (job Higgsfield → plan, moteur, prise, verdict), pistes audio, extraits de voix retenus, `words_*.json`, `budget.json`, planches de contrôle. Quelques Mo : les clips se retéléchargent depuis Higgsfield par leur id. Une traduction ou de nouveaux hooks faits des mois plus tard repartent de là.
