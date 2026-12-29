---
name: montage-candice
description: Monter un Reel 9:16 pour Candice Ryckeboer (mode, habits, idées cadeaux) à partir de sa vidéo brute et d'un brief — cuts automatiques selon le brief, motion design très clean et fluide sur de vrais fonds photo (velours, papier, lin, bureau, cadre doré), objets réels détourés, typo fine + serif italique. Utiliser dès que l'utilisateur envoie une vidéo ou un brief de Candice, dit « montage Candice », « vidéo Candice » ou « fais comme pour Candice ».
---

# Montage Candice — process

L'utilisateur envoie **le brief** et **la vidéo brute**. Tu fais valider **une seule chose** : la plaquette des visuels (§4.4). Ensuite tu montes à 100 % sans autre question. Le moteur est `reels/` (Remotion).

**Référence actuelle : `reels/src/edit/candice02.tsx` + `reels/src/candice/Scenes02.tsx`** (« 3 icônes mode de série »). `candice01` est l'ancienne DA. On reprend le niveau et la méthode, jamais les scènes telles quelles.

## 1. Direction artistique

Constant d'une vidéo à l'autre :
- **Typo « Éditorial » (validée)** : Instrument Serif partout, mot clé en italique. Titres énormes (200 à 560 px), petits textes 60 à 120 px. Une ligne ne dépasse pas ~960 px de large.
- **Sous-titres** : `mode: "line"`, `lineSize: 98`, `capY: 1330`, `softShade: true` (voile chaud, sinon illisible sur vêtement clair). Orthographe et noms propres corrigés d'après le brief.
- **Mouvement** : §2.

Change à **chaque** vidéo : fonds, matières, palette. Ils viennent du sujet (couleurs de sa pièce, du décor de la série, du vêtement cité). Pas de bibliothèque de fonds.

Rythme : un vrai effet toutes les 3 à 4 s ; jamais un titre simplement posé en haut ; jamais une longue séquence de texte seul.

Hook : l'effet démarre dès la première image, on voit de quoi ça parle, et rien ne couvre son visage ni sa tête.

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

1. **Transcrire** mot à mot (`tools/transcribe_parakeet.py`) → `src/edit/<id>.words.json`. Corriger noms et accents avec le brief.
2. **Couper** : `computeKeeps` + `dropWords` (blancs, hésitations, doublons : garder la meilleure prise, hors-brief). Donner la liste de ce qui a été coupé.
3. **Découper le texte en idées.** Pour chaque phrase, écrire la mise en scène qui la raconte (voir `references/CATALOGUE.md`), avec une animation propre. Personnage ou objet cité = on le **voit** à ce moment-là, avec un traitement différent à chaque fois.
4. **Plaquette** : chercher de bonnes photos (`tools/grab_images.py`), détourer (`tools/cutout.py`), assembler (`tools/plaquette.py`), envoyer, attendre la validation.
5. **Passer derrière elle** : `tools/matte.py` sur les seules plages utiles (~1,5 s de calcul par image), puis `behind` dans la scène.
6. **Son** : musique originale (`tools/make_music_candice02.py` comme base, ambiance qui suit les parties) à ~15 dB sous la voix ; SFX (`tools/make_sfx.py`) seulement sur les vrais mouvements.
7. **QC** (`tools/qc.sh <Id>`), corriger, puis rendu final.

Si la source est déjà montée : effacer ses sous-titres (`tools/clean_candice02.py`), puis figer les bords des plages propres (`tools/hold_edges.py`), sinon les anciennes images réapparaissent dans les fondus.

**QC : ce qui a été raté puis corrigé** : sous-titres blancs sur pull clair et dentelle ; dernière lettre d'un titre collée au bord ; nom crème sur ciel pâle ; bord coupé d'un détouré visible ; vêtements sombres trop petits.

## 5. Photos et droits

Le dépôt est **public** : les photos de séries ou de marques restent dans un dossier ignoré par git (`public/img/candice/c02/`), seules leurs sources sont versionnées. Rester sous ×1,8 d'agrandissement. Une image introuvable en bonne qualité : la demander.

Voir `references/LESSONS.md` pour les retours de l'utilisateur.
