# Learnings — pipeline oneshot

Lire en étape 0. Compléter en étape 6 après chaque prod.

---

## 2026-08-29 — Venalys / SUNDAY (le motard)

- Langue : US · Style : 3D CG Pixar · Modèle : Seedance 2.5, 30 s, 9:16, 720p, audio on
- **Retour global : très bien.** Shots, animation et voix tous validés par Victor.

### Ce qui a marché
- La génération unique de 30 s plutôt que 12 clips montés : plus fluide, raccords et rythme gérés par le modèle.
- La voix native de Seedance sur les répliques courtes : qualité jugée excellente, aucun retraitement.
- Le geste corporel univoque (main sur les fesses au contact de la selle) comme marqueur du sujet.
- Le marqueur secondaire refusé (la bouée qu'il regarde et ne prend pas) pour dire la gêne sans dialogue.
- Deux régimes de lumière opposés (doré matin / bleu intérieur) pour porter l'arc sans l'expliquer.
- Trois répliques seulement sur 30 s.
- Les décors générés vides en amont, un element chacun.

### À éviter
- **Ne jamais faire générer une planche storyboard illustrée** : le modèle bascule en illustration 2D et écrase la charte 3D, et les placeholders fuient en clair dans les légendes. Générer les 12 vraies frames et les assembler avec Pillow.
- **Un concept fondé sur une conséquence générique** (« il ne peut pas s'asseoir ») ne dit rien du sujet. Deux concepts ont été jetés pour ça avant d'arriver au bon.
- **Une métaphore anatomique habitée** (micro-ville dans le coussinet) : trop abstrait, le décor ne se lit pas.
- Placeholders `<<<id>>>` sur Seedance 2.5 : silencieusement ignorés, passer par `image_references`.

### Défauts constatés sur les frames, à surveiller
- Miroir entre les deux plans de la rime (moto à gauche puis à droite) → rime cassée.
- Personnage en lévitation sans appui au sol sur le plan du bond.
- Plans 2 et 3 en doublon de cadrage.
- Un plan de gros plan produit trop saturé le fait ressembler à une publicité produit et non à un objet humiliant.

### Notes techniques
- `nano_banana_2` échoue par intermittence sur les décors : relancer, ça repasse.
- Le rattachement d'une image d'une session Higgsfield antérieure via URL reconstruite échoue. Passer par le widget d'upload.
- Higgsfield propose parfois un preset qui remplace le prompt : refuser avec `declined_preset_id`.

---

## Bibliothèque des voix validées (Muse 2 : extrait en `audio_references`)

Une ligne par voix : concept → perso → modèle Flora et voix → run Flora → `media_id` Higgsfield. Un perso qui revient garde sa voix.

| Date | Concept | Perso | Voix (Flora) | Run Flora | media_id Higgsfield |
|---|---|---|---|---|---|
| 20/12/2026 | Test Muse 2 (Pixar, femme 56 ans) | narratrice / perso 50+ | Eleven v4, Ingrid `FFXYdAYPzn8Tw8KiHZqg`, stability 0,4 | `run_m172r6ytba0hfd2rg2n23kpr698mfj5v` | `87e11e14-20be-4119-b75c-0726b009c9a7` |

## 2026-12-20 — Test Muse 2 : voix en référence audio

- Perso Pixar (rendu solo `2cf4489c-618f-4092-b146-91973a918b45`) en @Image1 + extrait Ingrid de 14 s en @Audio1, réplique différente de l'extrait, clip de 10 s 9:16 (`fb69dde9-4ba6-40c4-91e1-68d5f322650c`, ~3 min de rendu, 10 crédits).
- **Voix reprise, validée par Victor (« c'est top »).** Décision : Muse 2 pour tous les types, voix des persos toujours par extrait validé en référence.
- Victor ne peut pas écouter les liens Flora : toujours envoyer les voix en fichiers joints.

## 2026-12-20 — Répartition des moteurs (décision de Victor)

- Banc d'essai Muse 2 / MAGI-2 / Happy Wan (4 tests × 3 moteurs, 8 s, 9:16) : Muse a le meilleur jeu d'acteur pour les persos qui parlent ; les trois se valent en UGC réaliste et sur l'étiquette du flacon (Happy Wan un peu flou en mouvement) ; MAGI-2 respecte le mieux le décor.
- Prix hors promo Muse (2,75 crédits/s annoncé) : Muse devient le plus cher. Décision : **Muse uniquement pour les plans où quelqu'un parle à l'écran ; Happy Wan 720p par défaut pour tous les plans muets** (chansons, visuels de voix off, inserts, b-roll) ; MAGI-2 en alternative.
- Vidéos mixtes : une seule voix Flora définie au début, reprise en voix off (Flora) et en @Audio des clips Muse. Fin de la « double vidéo » (vidéo parlée en arrière-plan + b-roll).
- À vérifier sur la première prod : même perso identique entre ses plans Muse et ses plans Happy Wan.
