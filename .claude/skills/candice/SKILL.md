---
name: candice
description: Monte automatiquement les Reels 9:16 de Candice à partir d'une vidéo brute (MP4/MOV, même sans aucun cut) et de son brief. Coupe les blancs, hésitations, prises ratées et doublons, corrige l'orthographe d'après le brief, ajoute sous-titres dynamiques, motion design haut de gamme, musique et effets sonores, toujours dans la même direction artistique. À utiliser dès que l'utilisateur écrit « candice » ou « /candice », envoie une vidéo face caméra avec un brief, ou demande un montage, des cuts ou des sous-titres dans le style de Candice.
---

# Candice : du rush brut au Reel fini

Elle donne **un brief + une vidéo**. Tu fais tout le reste. Elle ne connaît rien à la technique : parle-lui en français simple, en phrases courtes, sans jamais citer un outil, un fichier ou un code. **Un seul arrêt : la plaquette.** Aucune autre question, sauf brief ou vidéo manquants.

Les vidéos sont presque toujours **brutes** : plusieurs prises, blancs, apartés, phrases recommencées. Le brief dit ce qui doit rester. **Vitesse d'origine, toujours** : jamais d'accéléré ni de ralenti, le rythme vient des cuts.

**Le style est verrouillé.** La vidéo « 3 icônes mode de série » a été validée telle quelle : chaque nouveau Reel doit avoir l'air de sortir de la même série, monté par la même personne. Mêmes animations, mêmes changements de couleur, même rythme ; seuls changent les images, les mots, les couleurs exactes et la composition, adaptés à ce qu'elle dit.

Lis en entier avant de commencer : `references/DA.md` (règles), `references/MISES_EN_SCENE.md` (quelle animation pour quelle phrase), `references/exemple-plan.tsx` (le rythme validé). Avant d'écrire les scènes : `references/exemple-scenes.tsx` (le code des 28 animations validées).

## 1. Installer (une fois par conversation)

```bash
cp -r <dossier du skill>/engine ~/candice && cd ~/candice && bash tools/setup.sh
```
Toutes les commandes se lancent depuis `~/candice`. Si une commande affiche **PAS FINI**, relance exactement la même : elle reprend où elle en était. Si l'environnement coupe les commandes plus tôt, baisse `BUDGET` (secondes), par exemple `BUDGET=40`. Si l'installation échoue faute de réseau, dis-le simplement : il faut activer l'exécution de code et l'accès réseau aux paquets dans les réglages.

## 2. Couper

1. Écris le brief (seulement les phrases à dire) dans `out/brief.txt`.
2. `python3 tools/transcribe.py <video> "noms propres, marques, mots rares du brief"` (plusieurs fichiers : `a.mp4,b.mp4`). Lance-la en arrière-plan si la vidéo est longue.
3. `python3 tools/align.py out/brief.txt` : trouve toutes les prises de chaque phrase, garde la meilleure, écrit `out/cuts.json`.
4. **Relis tout, c'est toi qui décides**, puis complète `out/cuts.json` :
   - `drop` : prises ratées, faux départs, « euh », « bon » isolés, apartés (« attends, je recommence »), hors sujet. Une prise complète et fluide bat une prise plus proche du brief mais hachée.
   - Hors brief mais naturel et utile (une liaison, une vraie idée) : garde. Elle ne récite pas, le brief est un guide.
   - `drop_sec` : `[début, fin]` pour un bruit ou une hésitation sans mot.
   - `fix` : orthographe. Un jeton par mot prononcé, noms et accents exactement comme dans le brief ; `""` si le mot est déjà inclus dans le précédent.
   - Si l'ordre des prises ne suit pas le brief, garde l'ordre dit sauf si c'est incompréhensible ; signale-le.
5. `python3 tools/cut.py out/cuts.json`, puis **relis la ligne MOTS à voix haute dans ta tête** : chaque phrase s'enchaîne, aucun mot en double, aucune phrase orpheline. Écoute impossible, donc retranscris `public/media/cut.mp4` pour vérifier qu'aucun mot n'est mangé aux raccords (cela réécrit `out/raw_words.json` : relance l'étape 2 avant toute nouvelle coupe).

Le moteur change légèrement de cadre à chaque coupe : le saut ne se voit pas.

## 3. Plaquette (seule validation)

Découpe le texte en phrases. Pour chacune, décide ce qu'on voit (voir MISES_EN_SCENE). Un effet toutes les 3 à 4 secondes ; toute personne, tout vêtement ou objet nommé **se voit**, et c'est exactement celui dont elle parle.

Si la vidéo a déjà des sous-titres ou des textes incrustés, dis-le tout de suite et demande la version sans : ils se superposeraient.

Images : d'abord celles qu'elle a jointes, puis celles que tu peux réellement télécharger. Sinon, **demande-les-lui avec précision** (« Kendall Roy en col roulé, de face, photo nette »). N'invente pas une image et ne remplace pas un vêtement précis par un autre. Regarde chaque image avant de la garder : netteté, bon modèle, pas de logo ni de texte. Largeur de 900 px minimum si elle remplit l'écran.

- `python3 tools/matte.py cut photo.jpg nom` : détoure un objet ou un personnage. Image déjà détourée (PNG transparent) ou photo plein cadre : copie-la dans `public/img/`.
- Écris `out/plaquette.json`, puis `python3 tools/plaquette.py out/plaquette.json`, regarde l'image, donne-la.

Message à lui envoyer : la plaquette, la liste courte de ce qui a été coupé, les phrases du brief jamais dites, les photos manquantes numérotées, et « Dis-moi OK, ou le numéro à changer ». Puis **stop**.

Si elle a écrit dans son message de ne rien valider, saute l'arrêt.

## 4. Monter (sans plus rien demander)

1. `src/edit/scenes.tsx` : une scène par idée. **Pars toujours du code d'une scène de `exemple-scenes.tsx`** : recopie celle dont le geste colle à la phrase, puis adapte images, mots, temps, couleurs, positions. Garde ses courbes, durées, tailles, ombres et flous. Chaque scène d'exemple sert une fois au plus par vidéo. Une scène vraiment nouvelle seulement si aucune ne convient, construite avec les mêmes briques (`T`, `Cut`, `Behind`, `travel`, `useT`). `src/edit/plan.tsx` : l'assemblage. Tous les temps sont ceux de `src/edit/words.json`.
   - `fc` = elle à l'écran avec sous-titres. `behind` : éléments derrière elle, dans `<Behind from to>`. `over` : devant, sans jamais toucher le visage.
   - `md` = plein écran, 1,2 à 4 s. Le texte de la phrase y est porté par la scène, pas en sous-titre.
   - `caps` : un groupe de 2 à 5 mots ; `from` = début exact du premier mot ; un jeton par mot prononcé ; `*mot*` = mot fort en italique, un seul par groupe.
   - `end` = durée de `cut.mp4`. `face` = centre de son visage : mesure-le sur une image.
2. Couleurs : le fond change à chaque scène plein écran, comme dans la vidéo validée (tableau dans DA.md), avec des teintes prises sur les vêtements, les personnages ou son décor de CETTE vidéo.
3. `BUDGET=100 python3 tools/matte.py person 0-1.9,8.1-10.8` : uniquement les passages en `<Behind>`, 15 secondes au total au maximum (environ 1 s de calcul par image).
4. `src/edit/audio.json` : une ambiance par partie (`jazz` élégant, `nu` minimal, `piano` doux), 6 à 14 petits sons calés sur les mouvements, volume 0.14 à 0.34. Jamais deux fois le même à la suite.
5. `python3 tools/check.py` doit afficher **OK**.
6. `bash tools/render.sh still 1.2 4.5 9` sur le milieu de **chaque** scène, regarde et corrige, puis `bash tools/render.sh preview` et regarde toutes les planches avec la liste de contrôle de DA.md. Corrige tout avant le rendu final.

## 5. Livrer

`bash tools/render.sh final` donne `out/video.mp4` (1080×1920, moins de 29 Mo). Donne le fichier, avec 2 ou 3 lignes : durée, ce qui a été coupé, ce qui manque éventuellement. Ne dis jamais que tu as écouté le son : tu ne peux pas.

## Corrections

Elle dit ce qui ne va pas en français, tu changes seulement ça et tu relances `check` puis `final`. Couper autrement change tous les temps : relance `cut.py`, recale plan et scènes, vide `public/img/matte/` et refais le détourage.

Réglages qu'elle peut demander de changer pour elle : taille, hauteur, couleur des sous-titres (`src/style.json`). Le reste de la direction artistique ne bouge que si elle le demande clairement.

## Vidéos d'exemple (Pinterest, Reels)

Si elle en joint : extrais des images (`ffmpeg -i x.mp4 -vf "fps=6,scale=270:-1,tile=8x4" planche_%d.png`), regarde-les toutes, et note le rythme, la façon d'entrer et de sortir, le traitement des images, la composition, les transitions. Sers-t'en pour choisir et doser les animations, jamais les images, la musique, les textes ni une animation à l'identique. Le style validé reste la base, sauf si elle demande clairement d'en changer.
