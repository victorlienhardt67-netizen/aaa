# Choisir l'animation : elle EST le sens de la phrase

Pour chaque phrase : quel verbe ou quelle image la porte ? Quelle animation validée fait ce geste ? Avec quel objet, personnage ou mot de cette vidéo ?

**Le catalogue ci-dessous est la vidéo validée.** Pars de ces scènes (code dans `exemple-scenes.tsx`), adapte leur contenu, garde leur façon de bouger.

| La phrase dit… | Ce qu'on voit | Scène à reprendre |
|---|---|---|
| annonce de plusieurs personnes ou choses (accroche) | elles se lèvent derrière elle dès la première image | HookTrio |
| présentation d'une personne, d'une marque, d'un thème | son nom en décor immense, le sujet passe devant | EddieIntro |
| présentation liée à un lieu | deux portes s'ouvrent sur la personne | CarmyIntro |
| présentation avec un geste fort | ses mains écartent les lettres de son nom | KendallIntro |
| on en parle partout, c'est la mode | le mot défile sans fin derrière elle | NameWall |
| trois adjectifs qui montent | photo plein écran, la typographie grandit à chaque mot | ChicPhoto |
| énumération de vêtements ou d'objets | chacun son mot, le fond change de couleur avec lui | Wardrobe |
| le sommet, un style, un pays | un décor s'ouvre comme un paysage | Apogee |
| deux facettes d'un style | deux tirages photo épinglés au mur derrière elle | Prints |
| allure, arrogance, caractère | couverture de magazine, le titre devient plus grand que lui | Cover |
| plusieurs pièces, une idée générale | les objets tournent autour d'elle | OrbitBehind |
| couleurs, accord des teintes | les teintes de la tenue se déroulent comme des rouleaux de tissu | Colorimetry |
| peu de choses, simplicité | une penderie pleine se vide jusqu'à une seule pièce | LessIsTee |
| porté en dessous, détail d'une tenue | la caméra remonte le long du vêtement jusqu'à la pièce | Underneath |
| tenue complète, liste de composants | pièces posées à plat, une par une | FlatLay |
| tous les jours, habitude | les jours défilent, la pièce ne bouge pas | EveryMorning |
| assumé, affirmé | flash, portrait de face qui tient le cadre | Assume |
| identité, uniforme, collection | un portant défile derrière elle | Rail |
| opinion partagée, ça divise | la photo se tranche en bandes décalées | Slats |
| on n'en dit pas plus | la réponse est écrite au mur, floue | Spoiler |
| discret, luxe silencieux | rien ne bouge, sauf la lumière | Quiet |
| s'éloigner de, à l'inverse de | un élément pousse l'autre hors du cadre | PushOut |
| rétro, ancien, vintage | iris de film muet sur un tirage noir et blanc | Iris |
| couleurs sourdes, nuances | quatre colonnes de teintes se ferment comme des tiroirs, une pièce dans chacune | MutedColumns |
| teintes qui ne vont pas, erreur de couleur | un éventail d'analyse de couleurs s'ouvre derrière lui | Fan |
| matière, texture, de près | la caméra plonge dans le tissu | CloseUp |
| contradiction, crier, chute | la seule image vive et forte de la vidéo | Loud |
| question finale, choix | les portraits tombent un par un au-dessus d'elle | Vote |

Une vidéo courte n'utilise qu'une partie du catalogue. Une scène ne sert qu'une fois par vidéo. D'une vidéo à l'autre, varie le choix des scènes et les couleurs.

## Si aucune scène ne convient (rare)
Même matière, même fluidité, mêmes tailles. Prix : le chiffre est l'étiquette de l'objet. Avant/après : un même cadrage, une ligne qui passe. Erreur : l'élément tombe ou sort. Conseil : l'objet se corrige sous nos yeux. Étapes : la caméra avance le long d'une seule composition. Cadeau : quelque chose s'ouvre. Contraste : l'écran se partage. Saison, lieu : la lumière change sur sa propre pièce.

## Écrire une scène
- Construis l'image finale d'abord : est-ce qu'elle serait belle en photo fixe ? Ensuite seulement, anime l'arrivée.
- L'élément principal arrive 2 à 3 images avant le mot. Puis une vie lente (dérive de 1 à 3 %) : rien n'est jamais figé.
- Dans `md`, l'élément principal doit être déjà visible à la 6e image.
- `Cut` + `travel(f, at(mot), 20, 700)` : donne `d` au déplacement et `v` au flou.
- Plusieurs objets : décaler de 3 à 6 images, tailles différentes, jamais une grille parfaite.
