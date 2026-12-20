# Avec ou sans exemples : la fiche de style

Parfois le brief donne des exemples (une pub qui marche, un winner, un style, une vidéo d'une autre marque), parfois aucun. Dans les deux cas, le skill écrit **une fiche de style** dans `manifeste.style` avant la première image, et toutes les images et tous les prompts la suivent.

Ordre de priorité quand ils se contredisent : **brief > exemples > prods passées qui ont marché > défauts du type.**

## 1. Avec exemples : les analyser

Pour chaque exemple :

| L'exemple est… | Ce qu'on en tire |
|---|---|
| une vidéo (url, fichier) | télécharger dans `exemples/` (dossier à part, jamais exécuté) ; `planche.py bandes --n 12` (une planche lue en entier) ; coupes : `ffmpeg -i ex.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 \| grep -c pts_time` → durée moyenne de plan ; transcription (faster-whisper) → débit, texte des 3 premières secondes, chanson ou voix ou dialogues |
| un projet ou un job Higgsfield | `list_project_assets`, `get_project_asset_prompt` : **reprendre les prompts qui ont marché** presque tels quels ; les job ids d'images servent directement de références de style |
| une image | médium, palette, lumière, proportions |
| une vidéo YouTube | `video_analysis_create` (`youtube_url`, `mode: deep`) si elle ne se télécharge pas |

On remplit la fiche :

```
Médium        : une phrase qui le nomme (ex. « 3D animated feature film, Pixar quality, soft subsurface skin »).
Proportions   : en hauteurs de tête ; morphologie des persos.
Lumière       : deux régimes qui portent l'arc (ex. doré rasant avant / bleu plat pendant la gêne).
Palette       : 5 hex avec leur usage.
Cadrage       : échelles et mouvements dominants (gros plans visage, caméra à l'épaule, plongées…).
Rythme        : durée moyenne d'un plan, plans par hook, où tombent les coupes.
Son           : chanson / voix off / dialogues ; débit ; ambiance.
Texte         : sous-titres (style, taille), cartouche, textes à l'image.
Ce qui marche : une phrase de « director's note » sur ce que la vidéo raconte vraiment
                (SUNDAY : « le sujet n'est pas la douleur, c'est le manque »).
À ne pas copier : …
```

Puis on applique le champ `prendre` de chaque exemple (`style`, `rythme`, `casting`, `cadrage`, `ton`, `son`, `tout`) : seuls ces points de la fiche viennent de l'exemple, le reste vient du brief et des défauts. Sans `prendre` : style + rythme + cadrage.

**Ce qu'on ne copie jamais** : les persos d'une autre prod (sauf reprise voulue), une personne réelle, le logo, le produit ou l'identité d'une autre marque, un texte mot pour mot qui n'est pas dans le brief. D'une pub concurrente, on prend la structure et le rythme, jamais ses assets.

## 2. Sans exemple : défauts du type + prod la plus proche

1. Chercher la **prod passée la plus proche** (même type, même produit, idéalement un winner connu) dans le champ de contexte, puis dans les projets Higgsfield `WV-*` (`get_project_brief` → `style`). Si son concept est proche, sa fiche de style sert de base, recopiée et adaptée ; c'est la façon la plus sûre d'avoir un rendu qui a déjà marché.
2. Sinon, les défauts du type :

| Type | Style par défaut | Rythme par défaut |
|---|---|---|
| `chanson` | 3D animated feature film, Pixar quality ; deux lumières (froide et plate avant, chaude et dorée après) | plans de 2 à 4 s coupés sur les mots chantés ; refrain en gros plans |
| `voix_off` | le médium que suggère le concept (3D Pixar, pâte à modeler, papier découpé, marionnette, N&B années 30 ont tous marché) ; à défaut 3D Pixar | plans de 2 à 4 s, une image par idée |
| `persos` | 3D Pixar | réplique 5 à 7 s, réactions 2 à 3 s |
| `drama` | 3D Pixar, lumière naturelle de la pièce, une phrase de lumière par lieu | 4 à 7 s par plan, gros plans sur les paroles fortes |
| `realiste` | selfie au téléphone à bout de bras, lumière de fenêtre, peau naturelle, décor habité | répliques de 5 à 7 s, b-roll de 2 à 3 s |

3. Nouveau style : une **mini-bible de 5 lignes** (médium, proportions, lumière en deux régimes, palette de 5 hex, director's note), figée avant la première image.

## 3. Exemples d'appels

### A. Brief libre, comme l'écrit un humain

```
Workflow Victor. Clip chanson, petits ouvriers dans la jambe qui vident l'eau.
5 hooks (chansons Suno jointes, V1 à V5), body commun.
Hook 1 : « Il y a une raison pour laquelle vos jambes gonflent le soir… »
…
Body : « … »
Titre : LYNAE_C91_PETITS-OUVRIERS_MO-VICTOR_CW-RAPHAEL
Exemple de style : le clip pâte à modeler du mois dernier.
```
→ type `chanson` (pistes jointes), format `hooks_body`, langues par défaut (les 5), exemple cherché dans le champ de contexte puis dans les projets Higgsfield (« pâte à modeler »), `prendre` = style + rythme + cadrage. Sans pistes Suno IT/EN/ES/DE : FR seulement, dit dans le rapport.

### B. Une IA « winners » demande de nouveaux hooks

```json
{"mode": "hooks", "reprise": {"projet": "WV-PETITS-OUVRIERS"},
 "script": {"hooks": [{"id": 6, "texte": "…", "audio": "https://…/V6.mp3"}, {"id": 7, "texte": "…", "audio": "https://…/V7.mp3"}]},
 "langues": ["fr", "it"], "options": {"budget_eur": 15}}
```
→ seuls les plans des hooks 6 et 7 sont produits, avec les persos, le flacon, les décors et la bible de la prod d'origine ; versions 6 et 7 = nouveau hook + body d'origine, en FR et IT.

### C. Traduction d'un winner

```json
{"mode": "traduction", "reprise": {"projet": "WV-DE-CA-A-CA"}, "langues": ["it", "en", "es", "de"],
 "verbatims": {"it": {"hooks": {"1": "…"}, "body": "…"}}}
```
→ IT avec le verbatim fourni ; EN, ES, DE traduits par le skill, rétro-traductions dans le rapport.

### D. Point de contrôle humain

```json
{"mode": "complet", "options": {"arret_apres": "casting"}, "...": "…"}
```
→ s'arrête après le flacon, le casting et les voix avec `STATUT: EN ATTENTE` ; un humain répond « Claire : option 3, voix 2 » ; l'orchestrateur relance avec `reprise.manifeste` et cette phrase.
