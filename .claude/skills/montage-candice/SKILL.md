---
name: montage-candice
description: Monter un Reel 9:16 pour Candice Ryckeboer (mode, habits, idées cadeaux) à partir de sa vidéo brute et d'un brief — cuts automatiques selon le brief, motion design très clean et fluide sur de vrais fonds photo (velours, papier, lin, bureau, cadre doré), objets réels détourés, typo fine + serif italique. Utiliser dès que l'utilisateur envoie une vidéo ou un brief de Candice, dit « montage Candice », « vidéo Candice » ou « fais comme pour Candice ».
---

# Montage Candice — process

L'utilisateur envoie **le brief** et **la vidéo brute**. Tu livres le Reel monté à 100 %, sans validation intermédiaire, sauf s'il manque une image précise (voir §5). Le moteur est `reels/` (Remotion), le même que pour Robin. Seuls la DA, les scènes et les règles changent.

Exemple complet, à relire avant chaque montage : `reels/src/edit/candice01.tsx` + `reels/src/candice/Scenes.tsx`.

## 1. Direction artistique (validée)

Son univers est un **bureau d'écrivain la nuit** : rideau noir, laiton, lampe de banquier verte, bois chaud, un carnet orange.
- **Couleurs** : noir chaud `#141210`, crème `#F4EFE6`, laiton `#C8A96A`, vert bouteille `#1E4A37`. L'orange `#F2622E` est réservé à un seul détail par écran. Jamais de lime, de néon ni de dégradé flashy.
- **Polices** :
  - `CDisplay` (Inter Display Light 300 / Medium 500), petite et aérée ;
  - `CSerif` italique (Liberation Serif) pour LE mot clé.
  - Sous-titres : une seule ligne centrée (`capTheme.mode: "line"`), mots clés écrits `*mot*` (un astérisque par mot).
- **Fonds** : toujours une **vraie photo** plein cadre (`public/img/candice/plate_*.jpg`) qui dérive lentement, jamais un aplat ni un décor dessiné en CSS.
  - Fonds existants : `velvet`, `paper`, `linen`, `desk`, `frame`.
  - Nouveau fond : Seedream 5 Pro 16:9, recadré au centre avec `tools/plate.py`.
- **Objets** : photos produit réelles **détourées** (BiRefNet), ombres portées douces, couleurs naturelles.
- **Texte** : peu de mots, petits, toujours à l'intérieur du cadre utile (marges ≥ 100 px, rien sous y 1750). Le texte sort d'un masque, sans boîte ni pastille.

## 2. Mouvement (ce qui fait « qualitatif » vs « cheap »)

- Courbe **expo-out** `bezier(0.16,1,0.3,1)` pour toutes les entrées ; `smooth` pour les fondus. Jamais de rebond, de wiggle ou de pop élastique.
- **Flou de mouvement directionnel** proportionnel à la vitesse (`Obj`/`MBlur`).
- La caméra bouge toujours : le fond dérive moins que les objets (parallaxe).
- Changement de scène fluide : `flow: true` dans la config (fondu + poussée + mise au point sur 8 images). Pas de cut sec.
- Les animations se chevauchent légèrement. On ne fait pas apparaître les éléments un par un comme dans un diaporama.

## 3. Règles de l'utilisateur (non négociables)

1. **Pas over-monté. Clean de ouf.** Une idée par écran, minimaliste sans être vide.
2. **Jamais deux fois le même procédé dans une vidéo.** Chaque séquence motion utilise un dispositif différent (voir `references/CATALOGUE.md`).
3. Chaque visuel **illustre exactement ce qu'elle dit** : le bon produit, la bonne marque, le bon mot, au bon moment (calé au mot près).
4. Qualité des exemples préférés : n°4 enveloppe (contenu qui change dans un objet réel sur fond tissu), n°5 collage tactile papier, n°6 pièces mode détourées sur fonds texturés et cadres dorés.
5. Pas de décor « bricolé » en code (enveloppe en CSS, cadre en dégradé…) : ça fait cheap. Un vrai visuel généré ou fourni.

## 4. Process

1. **Brief + transcription.** Transcrire mot à mot (ElevenLabs Scribe, sinon `faster-whisper` small fr) → `src/edit/<id>.words.json` au format `[{t,s,e}]`.
   - Si la vidéo a déjà des sous-titres incrustés : nettoyer avec `CLEAN_T=140 CLEAN_D=13 python3 -I tools/clean_subs.py src dst y0 y1 x0 x1` en limitant x à la zone du recadrage 9:16. Puis `tools/reframe.py`.
2. **Cuts auto** selon le brief : `computeKeeps` + `dropWords` (hésitations, répétitions, prises ratées, tout ce que le brief dit d'enlever).
3. **Plan.** Lister chaque produit ou vêtement cité. Alterner face cam (zooms variés, titre en overlay pour le « profil » ou le thème) et séquences motion, chacune avec un procédé du catalogue jamais utilisé avant dans la vidéo.
4. **Visuels.** Réutiliser `public/img/candice/` si c'est le même objet. Sinon, générer le produit exact (Seedream 5 Pro, packshot fond neutre) puis détourer (BiRefNet), ou utiliser l'image fournie. Rogner à l'alpha.
5. **Code** : `src/edit/<id>.tsx` (copier `candice01.tsx`), enregistrer dans `src/Root.tsx`, `npx tsc -p .`.
6. **QC** : `tools/qc.sh <Id>`. Relire chaque planche :
   - textes qui débordent ;
   - restes de sous-titres ;
   - objets coupés ;
   - deux scènes qui se ressemblent ;
   - zone basse Instagram libre.
7. **Rendu** : `npx remotion render src/index.ts <Id> out/<id>.mp4 --crf=17 --audio-bitrate=256k`. Envoyer le mp4, puis commit + push.

## 5. Quand demander des images

Si elle cite un **vêtement ou un objet précis** (modèle, marque, couleur) que tu ne peux pas représenter fidèlement par génération, ou si le brief dit « mettre la photo du produit » : demander à l'utilisateur les photos produit (fichiers, pas de liens Pinterest/Instagram, bloqués ici). Lister exactement : nom, moment dans la vidéo, ce qu'il faut voir.

## 6. Budget

Comme pour Robin : générer le minimum. Réutiliser les fonds et les objets existants. Un fond ≈ 409 crédits, un détourage ≈ 15.

Voir `references/LESSONS.md` pour les retours de l'utilisateur.
