---
name: workflow-victor
description: "Workflow Victor : fabrique une pub vidéo Lynaé de bout en bout, en autonomie, à partir d'un brief (script, hooks, chansons, persos, exemples ou rien). Muse Video 2 pour les plans parlés, Happy Wan 720p pour les plans muets, voix Flora, casting et voix choisis seul sur mesures, contrôle de chaque clip, montage, FR + IT, EN UK, ES, DE, 40 € max par vidéo. Modes : complet, nouveaux hooks d'un winner, traduction, variante, plan. Fait pour être appelé par un humain ou par une autre IA."
---

# Workflow Victor : brief → vidéo FR + 4 langues, sans intervention

Ce skill fait tout seul ce qu'une prod oneshot faisait avec Victor : plan, casting, voix, frames, clips, contrôle, montage, livraison, traductions. **Il ne pose pas de questions** : à chaque endroit où un humain aurait tranché, il décide selon les règles ci-dessous, écrit sa décision et sa raison dans le manifeste, et liste ce qu'un humain devrait vérifier. Objectif : pas parfait, mais une vidéo qu'on ne refait presque pas.

Vaut pour la marque **Lynaé** (references/marque-lynae.md). Mis à jour le 20/12/2026.

## Pour une autre IA : l'essentiel en 10 lignes

1. **Entrée** : un brief libre ou un brief JSON normalisé (references/contrat.md § 2). Seul le texte est obligatoire (plus la piste audio pour une chanson).
2. **Modes** : `complet` (défaut), `hooks` (nouveaux hooks d'une prod existante, mêmes persos), `traduction`, `variante`, `plan` (chiffrage seul).
3. **Sortie** : vidéos 9:16 720p par version et par langue, zips, `SOURCES_{TITRE}/manifeste.json` (toute la mémoire de la prod), copie du manifeste dans le Brief du projet Higgsfield `WV-{CODE}`.
4. **Dernière ligne de réponse, toujours** : `STATUT: OK|À VÉRIFIER|EN ATTENTE|BLOQUÉ|ÉCHEC — raison — coût € — fichiers` (references/contrat.md § 3c).
5. **Budget** : 40 € par vidéo par défaut (`options.budget_eur`), langues et reprises comprises. Le skill s'arrête avant de dépasser (`BLOQUÉ`).
6. **Humain dans la boucle (facultatif)** : `options.arret_apres` = `plan`, `casting` ou `preview` → `EN ATTENTE` ; on relance avec `reprise` et des corrections en texte libre.
7. **Contexte** : le champ `contexte` du brief (notes, lien vers la mémoire du pipeline) prime sur la mémoire du skill.
8. Le skill n'écrit pas le texte publicitaire à partir de rien, ne compose pas de chanson, ne publie rien.
9. Retrouver une prod plus tard : projets Higgsfield `WV-*` → `get_project_brief`.
10. Une leçon nouvelle se renvoie dans `manifeste.journal` et dans le champ de contexte.

## Fichiers du skill (lire au moment indiqué, pas tout d'un coup)

| Fichier | Quand |
|---|---|
| references/contrat.md | étape 0 : brief normalisé, sorties, modes, reprise |
| references/marque-lynae.md | étape 0 : produit, flacon, ids, casting, voix validées |
| references/journal.md | étape 0 : décisions fixes de Victor, constats techniques |
| references/exemples.md | étape 1 : fiche de style avec ou sans exemples |
| references/types.md | étape 2 : type, format, découpage, branches, frame ou références |
| references/moteurs.md | étape 2 : quel moteur pour quel plan, outils, prix |
| references/casting-voix.md | étape 3 : flacon, casting automatique, voix automatiques, voix off |
| references/prompts.md | étapes 3 à 5 : gabarits d'images et de clips, garde-fous, refus NSFW |
| references/qa.md | étapes 3 à 7 : contrôle des images et des clips, échelle de reprises |
| references/montage.md | étapes 5 à 8 : `prod.json`, montage, livraison, archive |
| references/traduction.md | étapes 5 et 9 : les 4 langues |
| scripts/budget.py | tout au long : estimation, garde-fou, dépenses |
| scripts/planche.py | contrôle visuel (bandes de clips, options de casting, grilles) |
| scripts/voix.py | choix des voix sur mesures, voix d'un perso d'un clip à l'autre |
| scripts/montage.py | transcription, découpe, contrôle des clips, previews, rendu, zips |

Les scripts se copient dans le dossier de prod (`cp scripts/*.py prod/`). Dépendances : `ffmpeg`, Python 3 avec `numpy`, `Pillow`, `librosa`, `soundfile`, `faster-whisper` (`pip install --break-system-packages …` si absents). Connecteurs : Higgsfield (images, clips, projets), Flora (voix), HeyGen (doublage des répliques en langues).

## Règles qui ne bougent pas

- **Moteur par plan** : quelqu'un parle à l'écran → Muse Video 2 (`muse_video_2_0`) ; personne ne parle → Happy Wan 720p (`happy_wan`, `resolution: 720p`, `generate_audio: false`) ; plan muet raté deux fois → MAGI-2. Kling, Omni et Seedance ne servent plus aux nouvelles prods.
- **Une voix par perso, la même partout** : extrait Flora validé en `@Audio` de chaque clip Muse du perso, et même voix Flora pour sa voix off.
- **Références très complètes** (rendu solo, planche, vues vides des lieux, flacon, objets), les mêmes pour Muse et Happy Wan. Frame de départ seulement quand la règle de references/types.md § 5 le demande. En Happy Wan, `start_image` ne se combine avec aucune référence.
- **Le flacon d'abord**, validé seul, puis en référence sur chaque plan produit. Jamais modifié en traduction.
- **Texte du brief mot pour mot** dans les voix et les sous-titres ; aucune promesse ajoutée.
- **Un plan, un geste, un mouvement de caméra** ; un seul état du perso par clip.
- **Tout contrôler avant de montrer** ; une reprise change la consigne ou la méthode, jamais le même prompt relancé.
- **Tout calcul pendant la file vidéo** (machine à 2 cœurs) ; plans Happy Wan lancés en premier (les plus lents).
- **Manifeste à jour après chaque étape** : une prod interrompue se reprend depuis lui.

## Déroulé

Durée visée : 1 h à 1 h 30 pour une prod complète FR, + ≈ 15 min par langue.

### Étape 0 — Contexte (rien n'est dépensé)

1. Lire le brief ; le transformer en brief normalisé (references/contrat.md § 2). Chaque supposition → `hypotheses`. Pas de script → `STATUT: BLOQUÉ` ; chanson sans piste → `BLOQUÉ`.
2. Lire references/marque-lynae.md, references/journal.md, le champ `contexte` du brief, et `get_memory` (Higgsfield, une fois).
3. **Mode `hooks`, `traduction`, `variante` ou reprise** : charger le manifeste (`reprise.manifeste`, sinon `get_project_brief` du projet `reprise.projet`). Winner fait avant ce skill : reconstruire le manifeste depuis le projet Higgsfield (references/contrat.md § 4). Ne rien refaire de ce que `etat.fait` contient.
4. Projet Higgsfield : `list_workspaces` (workspace Lynaé), `create_project` nommé `WV-{CODE}` (sauf reprise), `folder_id` sur **toutes** les générations.
5. Dossier de prod : `prod/` avec `clips/`, `qa/`, `extraits/`, `exemples/` ; copier les scripts ; `python3 budget.py init --plafond {budget_eur}` ; relever le solde (`balance`) → `budget.py solde higgsfield X`.
6. Écrire le premier `manifeste.json` (`etat.etape = "contexte"`).

### Étape 1 — Fiche de style

references/exemples.md : avec exemples, les analyser (planches, coupes, transcription, prompts des projets Higgsfield) ; sans exemple, prod `WV-*` la plus proche, sinon défauts du type. Résultat : `manifeste.style`, figé avant la première image.

### Étape 2 — Plan de prod et chiffrage

1. **Type et format** (references/types.md § 1-2) → `decisions`.
2. **Découpage** en plans et **fiche par plan** (types.md § 3) : moteur, références, voix, ancre, frame oui / non (types.md § 5), plans à risque.
3. Vidéo mixte ou réaliste : phrase par phrase, ce qui est dit à l'écran (Muse) et ce qui passe en voix off de la même voix sur des plans muets.
4. **Chiffrer** : `python3 budget.py estime muse=… happy_wan=… image=… flora=… heygen=… genjutsu=…` (secondes de clips, avec `prises_risque` sur les plans à risque, langues comprises).
   - Code 3 (dépassement) : réduire dans cet ordre (durées au plus juste ; une seule prise sur les plans à risque ; références seules au lieu de frames ; clips longs d'ambiance plus courts ; langues sans piste retirées) et rechiffrer. Toujours au-dessus : `STATUT: BLOQUÉ — budget estimé X € > plafond`.
5. Mode `plan` ou `arret_apres: plan` : manifeste à jour, `STATUT: EN ATTENTE`.

### Étape 3 — Flacon, casting, lieux, voix (un seul lot, en parallèle)

references/casting-voix.md, gabarits de references/prompts.md § 1, contrôle de chaque image par references/qa.md § 2.
- Flacon stylisé (bibliothèque d'abord), contrôlé seul.
- 3 options par perso principal → planche `planche.py options` → note sur 10 → choix, planche complète, états, élément de référence.
- Vues vides des lieux ; objets qui comptent.
- Voix : bibliothèque d'abord ; sinon 3 propositions Flora (extrait joué de 12-15 s) → `voix.py choisir` → `media_import_url`.
- Pendant ce temps, les plans sans perso partent (étape 5).
- `arret_apres: casting` : planches et extraits dans `SOURCES_{TITRE}/`, `STATUT: EN ATTENTE`.

### Étape 4 — Frames de départ (seulement les plans qui en ont une)

`generate_image_batch` (lots de 12), gabarit prompts.md § 1e. Contrôle : `planche.py grille`, puis qa.md § 2 ; une frame fautive se refait avant tout clip. Rime : la seconde frame se fait en éditant la première.

### Étape 5 — Clips

1. Prompts : prompts.md § 2 (muets) et § 3 (parlés), garde-fous du § 4 selon les risques du plan. Durée = plan + 1 s (min. 4 s Muse, 3 s Happy Wan).
2. Lancer par lots de 12 (`generate_video_batch`), **Happy Wan d'abord**, deux prises d'emblée sur les plans à risque. Chaque job → `jobs.tsv` (job, plan, moteur, prise) et `budget.py ajoute`.
3. Récupérer chaque clip dès qu'il sort (`jobs_wait` ≤ 15 s en boucle, `curl` dans `clips/{id}.mp4`) et le contrôler aussitôt (étape 6) pendant que les autres tournent.
4. **Pendant la file** : `prod.json` (references/montage.md), `montage.py prod.json transcribe` des pistes, voix off générées et traitées (casting-voix.md § 4), préparation des langues (references/traduction.md § 3).

### Étape 6 — Contrôle des clips et reprises

references/qa.md § 3 à 5 : `montage.py qa`, `planche.py bandes` (lues en entier), mots des plans parlés, `voix.py clips --ref`, même perso entre Muse et Happy Wan. Verdict par prise. Avant chaque reprise : `budget.py peut …` (code 3 = on garde la meilleure prise et on la signale). Échelle : reprise A (consigne corrigée) → reprise B (changer de méthode) → reprise C (correction locale) → plafond (4 générations par plan muet, 5 par plan parlé).

### Étape 7 — Montage et previews

`montage.py prod.json timeline V` pour chaque version, puis `hooks` et `build` en 360p. Contrôle avant livraison (qa.md § 6) ; corriger dans `prod.json` (`head`, `fit`, `trans`, `voice`) ou refaire un clip. `arret_apres: preview` → previews dans `SOURCES_{TITRE}/`, `STATUT: EN ATTENTE`.

### Étape 8 — Livraison FR

`montage.py prod.json deliver "{TITRE}"` en arrière-plan dès que les previews passent. Puis l'archive `SOURCES_{TITRE}/` (montage.md) et les copies du manifeste : Brief du projet Higgsfield (`update_project_brief`, résumé de 10 lignes + JSON), champ de contexte s'il existe.

### Étape 9 — Les 4 langues

Si `langues` en contient (par défaut les 4) : references/traduction.md. Une langue à la fois au rendu, chacune livrée dès qu'elle est prête ; langue sans piste de chanson : non produite, signalée.

### Fin

Message court (references/contrat.md § 3c) : livrables, décisions prises seul qui comptent, points `a_verifier`, coût par poste (`budget.py etat`), puis la ligne `STATUT`.

## Décisions prises seul (là où un humain aurait été consulté)

| Situation | Décision | Où c'est écrit |
|---|---|---|
| Type de vidéo ambigu | le plus probable d'après le brief | `decisions` |
| Frame de départ ou références seules | règle types.md § 5 (`options.frames` prime) | fiche du plan |
| Choix entre 3 options de perso | note sur 10 (casting-voix.md § 2) | `persos[].scores`, `pourquoi` |
| Choix de voix | `voix.py choisir` ; une voix jamais entendue → `a_verifier` | `persos[].voix` |
| Traductions sans verbatims | le skill traduit ; rétro-traduction FR | `hypotheses` |
| Défaut qui résiste aux reprises | meilleure prise gardée | `a_verifier`, statut `À VÉRIFIER` |
| Budget qui ne suffit plus | on s'arrête avant de dépenser | statut `BLOQUÉ` |
| Outil en panne (Muse, Happy Wan) | Happy Wan → MAGI-2 ; Muse : attendre puis réessayer, sinon `ÉCHEC` (les plans parlés ne changent pas de moteur) | `decisions` |
| Refus NSFW | reformuler (prompts.md § 5), puis changer la mise en scène | fiche du plan |

## Pièges connus

- **Prix Muse** : promo à 1 crédit/s annoncée jusqu'au 22/12/2026, 2,75 annoncé ensuite. `budget.py` bascule seul ; vérifier une fois avec `estimate_video_cost` et le noter dans le journal.
- **Muse** n'a pas de `start_image` : frame passée en @Image1 avec `The video opens exactly on @Image1`. Toujours écrire la réplique, sinon le perso répète l'extrait de voix.
- **Happy Wan** ajoute parfois de la musique : `No music` dans chaque prompt.
- **Lynaé** se dit « li-na-É » : `The brand name Lynaé is pronounced "li-na-É".` dans chaque clip où le nom est dit.
- **Solde Higgsfield partagé** par tout le workspace : une autre prod en parallèle le fait baisser aussi.
- Presets proposés par Higgsfield : refuser ; placeholders `<<<id>>>` : ignorés, passer les images en `image_references`.
- L'IA ne voit ni n'entend : elle lit des planches et des mesures. Le timbre, l'accent et le jeu fin restent à écouter par un humain : le dire dans `a_verifier` quand c'est nouveau.
