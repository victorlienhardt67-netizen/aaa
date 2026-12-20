# Flacon, casting et voix : choisis par le skill

Avant, un humain choisissait entre 3 options de perso et 3 voix. Ici, le skill génère toujours les 3 options, **les juge sur une grille, choisit, et garde les deux autres** dans le manifeste : un humain peut changer d'avis plus tard d'une ligne (« Claire : option 3 »), et seuls les clips de ce perso sont refaits.

## 1. Ordre du lot (tout en parallèle, 10 à 15 min)

1. **Flacon** dans le style du concept (references/prompts.md 1d), d'abord chercher dans la bibliothèque (references/marque-lynae.md, champ de contexte, prods `WV-*`) un flacon déjà stylisé dans ce style. Contrôlé seul (étiquette exacte, forme, taille) avant tout plan produit.
2. **Casting** : 3 options par perso principal (§ 2).
3. **Lieux** : vues vides (references/types.md).
4. **Voix** : 3 propositions par voix à créer (§ 3).
5. Objets qui comptent (téléphone, tasse, page produit) en image seule, à leur taille réelle.

Les clips et frames sans perso partent dès que leurs références sont prêtes ; seuls les plans d'un perso attendent son choix.

## 2. Casting automatique

### Qui a des options

- **3 options** : chaque nouveau perso principal (celui qui parle ou qui porte l'histoire).
- **Une seule proposition** : perso imposé (`persos[].impose`), personne réelle (Anne : ses photos, ses lunettes noires), perso qui revient d'une prod précédente (mode `hooks`, suite), figurants et seconds rôles muets.

### Faire les options

Rendu solo au gabarit 1a de references/prompts.md, dans le style de la bible, trois visages, coiffures et tenues vraiment différents (écrits explicitement dans chaque prompt). Règles de casting de la marque (references/marque-lynae.md) dans les trois. Puis :

```
python3 scripts/planche.py options --titre "Claire (héroïne, 56 ans)" --out casting/claire.jpg opt1.png opt2.png opt3.png
```
et lire la planche.

### Juger (note sur 10, notée dans `persos[].scores`)

**Éliminatoire** (l'option est refaite une fois, sinon écartée) : âge visiblement faux, règle de casting de la marque non respectée (corpulence, air enceinte ou obèse), anatomie fausse (mains, doigts, membres), texte ou label dans l'image, pas en pied, fond non neutre, ressemble à une célébrité ou à un perso d'une autre prod.

| Critère | Points | Ce qu'on regarde |
|---|---|---|
| Âge et rôle lisibles | 3 | on lui donne l'âge du brief au premier coup d'œil ; on comprend qui elle est (ouvrière, retraitée, mère…) |
| Fidélité au style | 2 | même médium, mêmes proportions, même palette que la bible et les exemples |
| Lisible en petit | 2 | visage expressif et silhouette reconnaissable à la taille d'un téléphone, à 1 m |
| Sympathie, identification | 2 | la cible (femmes de 52 ans et plus) peut se dire « c'est moi » ou « c'est ma voisine » : ordinaire, chaleureuse, jamais mannequin |
| Distincte des autres persos | 1 | couleur de tenue, coiffure et silhouette différentes des autres persos de la prod |

Choix : la meilleure note ; à égalité, la plus distincte des autres persos. Écrire la raison en une ligne dans `persos[].pourquoi`.

### Après le choix

Planche complète (gabarit 1b) faite **avec l'option choisie en référence**, puis les états (avant, après) par retouche de cette même image : même visage. Élément de référence Higgsfield créé depuis le **rendu solo**, jamais depuis une planche multi-vues. Mélange demandé plus tard (« le visage de la 1 avec la tenue de la 3 ») : une édition de ce seul perso.

## 3. Voix automatiques

Vaut pour tout perso qui parle à l'écran et pour le narrateur d'une voix off. **La même voix** sert ensuite partout : voix off Flora (mêmes modèle, `voice_id` et réglages) et `@Audio` des clips Muse du perso. C'est ce qui garantit qu'on reconnaît la même personne d'un bout à l'autre.

### Avant de proposer : la bibliothèque

Une voix déjà validée qui convient au profil (âge, sexe, ton) se reprend **sans propositions** : bibliothèque de references/marque-lynae.md, champ de contexte, manifestes des prods `WV-*`. Un perso qui revient garde toujours sa voix.

### Les 3 propositions

1. **Décrire une personne, pas une voix** : un·e [âge] ans ordinaire, pas un acteur ni une voix off, 2 ou 3 traits concrets (un peu voilée, rythme irrégulier, petites respirations), une diction de tous les jours. La voix colle au physique du perso.
2. **Trois voix vraiment différentes** pour ce profil, sur Flora : Eleven v4 (`voice_id` ElevenLabs, `stability` 0,35-0,45), ElevenLabs v3 (jeu entre crochets), Gemini 3.1 Flash TTS (`fr-FR`, voix nommées). Jamais une « voix de pub », jamais trop jeune pour un perso mûr.
3. **L'extrait : 12 à 15 s, joué, pas lu.** Une réplique écrite pour le perso, dans sa façon de parler, qui passe par **deux ou trois émotions** (confidence, surprise, petit rire, agacement), avec hésitations et respirations. **Jamais une réplique de la pub** (le perso la répéterait). La même réplique pour les trois propositions.
4. Télécharger les trois (`media.flora.ai`) dans `extraits/`, puis :

```
python3 scripts/voix.py choisir --profil femme:56 --texte "réplique exacte de l'extrait" --json extraits/claire.json extraits/claire_1.mp3 extraits/claire_2.mp3 extraits/claire_3.mp3
```

Le script élimine (texte faux si la transcription est possible, extrait < 8 s, pas de voix) et note : hauteur adaptée au profil (30 %), expressivité en demi-tons (30 %), dynamique d'énergie (15 %), débit (15 %), pauses (10 %). **La première du classement est retenue.** Repère : sur le profil `femme:55`, la voix Ingrid validée à l'oreille par Victor sort première (0,93).

5. Toutes éliminées : 3 nouvelles propositions, une fois. Encore rien : la meilleure note non éliminée, signalée dans `a_verifier`.
6. Retenue : `media_import_url` de l'URL Flora → `media_id` Higgsfield ; écrire dans `persos[].voix` (modèle, `voice_id` ou nom, réglages, url, `media_id`, mesures) et dans la bibliothèque du champ de contexte.

Une voix jamais entendue par un humain est toujours listée dans `a_verifier` (« voix de Claire, nouvelle : à écouter ») : le timbre et l'accent se jugent à l'oreille, les mesures ne font que trier.

### Dans les clips

- `audio_references` = l'extrait retenu (le même `media_id` dans tous les clips du perso) ; prompt : `[PERSO] (@ImageN), in the voice from @AudioN (same timbre, age and warmth)`. L'ordre des @Audio est fixé une fois pour la prod ; 5 voix au plus par clip.
- Contrôle après les clips : `voix.py clips --ref` (references/qa.md, § 3).
- Voix qui ne colle pas au perso (trop jeune, trop lisse) : nouvelles propositions avec un extrait plus joué, plutôt que corriger par le prompt.

## 4. Voix off

- Générée sur Flora avec la voix retenue, d'une traite par version (hook + body), morceaux ≤ 450 caractères coupés aux fins de phrase, générés en parallèle puis recollés.
- Traitement : `atempo` 1,15 à 1,17, blancs de plus de 0,35 s raccourcis à 0,25 s, jamais un mot coupé ; français de France sans accent.
- Contrôle : transcription = texte du brief (tolérance : nombres, élisions) ; sinon regénérer le morceau fautif.
