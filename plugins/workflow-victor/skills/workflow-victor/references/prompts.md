# Gabarits de prompts (formulations qui ont marché)

Tirés des prompts finaux de 57 prods Higgsfield (oct.-déc. 2026) : une formulation est ici parce qu'elle figure dans la **dernière** version d'un plan, sans reprise ensuite. Prompts en **anglais**, répliques **en français entre guillemets**. Les crochets `[…]` sont à remplir ; tout le reste se recopie tel quel.

Règles d'écriture :
- **Dire ce qu'apporte chaque référence** (`@Image2 defines the bottle…`). Jamais une image sans rôle.
- **Le jeu s'écrit en gestes**, pas en adjectifs : `she lowers her eyes, exhales, closes her hand around the ring`, jamais `she is sad`.
- **Un plan, un geste, un mouvement de caméra nommé.**
- En image, décrire ce qu'on veut voir ; en vidéo, les garde-fous négatifs (`never morphs`, `never changes`) marchent : on les met.
- Recopier mot pour mot le bloc de style et le bloc de rôles d'un perso sur tous ses plans, Muse comme Happy Wan.
- Dans tout texte dit : « Lynaé » (jamais « Lynae »), nombres écrits comme ils se disent.

## 1. Images

### 1a. Rendu solo d'un perso (et ses 3 options)

```
Image 1 is ONLY a STYLE reference: copy its exact [médium] rendering. Do not copy its characters; draw a completely different [woman/man].
Subject: [prénom], [âge]-year-old French [rôle], [corpulence : soft and full-figured, never obese, never pregnant-looking].
Face: [forme, traits, rides d'expression adaptées à l'âge]. Eyes: […]. Eyebrows: […]. Skin: […].
Hair: […]. Silhouette: exactly two arms, two hands, five fingers each. Wardrobe: […], no badge, no insignia, no logos.
Lighting: soft even studio light. Colour: [palette de la bible].
Pose: neutral reference stance, front-facing, hands empty, arms relaxed.
Camera: 50mm straight on, full body with feet in frame.
Background: flat neutral grey studio backdrop. No text.
```
Réaliste : remplacer les deux premières lignes par `Candid smartphone photo, natural flat daylight, natural skin texture with pores and fine lines, no filter, no retouching, ordinary clothes.` Jamais « cinematic », « flawless », « beauty lighting ». Les 3 options : même gabarit, trois visages, coiffures et tenues **vraiment** différents, écrits explicitement.

### 1b. Planche complète du perso retenu

```
Image 1 is [prénom]: keep her face, hair, body proportions and outfit exactly.
Character reference sheet: three full-body views side by side (front, three-quarter, side), then a row of four facial expressions ([neutre, sourire, gêne, soulagement]).
Same rendering as image 1. Feet in frame. Flat neutral grey studio background. No text, no labels, no numbers.
```
États (avant / après) : éditer le rendu solo (`Edit image 1. Keep the face, hair and outfit exactly. Change only …`), une planche par état, mêmes hauteurs.

### 1c. Vue vide d'un lieu (16:9, 4k)

```
[Style]. Empty [lieu], seen from [face / côté A / côté B]. Nobody in the scene. [liste courte et figée des meubles et objets, avec leur place].
[Phrase de lumière du lieu]. No text, no signs, no posters with letters.
```
Vues B et C : `The exact same empty room as image 1, from a new camera position: […]. Same furniture, same objects at the same places, same light.`

### 1d. Flacon dans le style du concept (une fois par prod, réutilisé partout)

```
Image 1 is the exact product bottle: Boston round amber glass, ribbed cap, black rubber dropper bulb, teal label with the Lynae logo, big white words "COMPLEXE DRAINANT", beige band at the bottom.
Redraw this exact bottle in [médium du concept], keeping its shape, proportions, label layout and colours; the label text stays fully legible and spelled exactly.
At its real small size: about 11 cm tall with the dropper, smaller than a hand. Label facing the camera. Soft contact shadow. Plain [couleur] background. Nothing else in the image.
```
Texte de l'étiquette illisible ou faux : refaire en `gpt_image_2_6`.

### 1e. Frame de départ

- Sur une vue de lieu : `Image 1 is the background plate: keep it exactly, same camera, same framing, same light. Do not add, remove or move any object. Only add [persos] at [places], [poses], [objets en main]. Images 2-3 define the characters: keep faces, hair, outfits exactly. Vertical 9:16. No captions, no subtitles, no watermark, no added text.`
- Changement de pose dans le même cadre : `Edit image 1. Keep image 1 exactly identical: same camera position, same framing, same set, same lighting. Change only [N] things: […]. Nothing else changes. Exactly two hands per person.`
- Rime avant / après : la seconde frame **en éditant la première**.
- Texte voulu : `… a [panneau / écran] that reads exactly "[TEXTE]". No other text anywhere.` (modèle `gpt_image_2_6`).
- Nettoyer une image : `Erase completely every subtitle, caption and text overlay: no text anywhere except the bottle label.`

### 1f. Composition

- Composition verticale décrite (haut / milieu / bas). Jamais « split screen », « grille », « panneaux », sauf mosaïque voulue.
- Un symptôme **se lit sans le son** : geste univoque + objet marqueur (cellulite = peau capitonnée sur jambes nues, elle soulève l'ourlet ou se regarde au miroir ; marques de chaussettes = chaussettes baissées, sillons ; ventre = ballon sous le tablier).
- Tête, buste, genoux et pieds dans le même sens ; de profil en cas de doute.
- Une action par main.

## 2. Clips muets (Happy Wan ; MAGI-2 en secours)

### 2a. Références seules (cas par défaut)

```
[ASSET ROLES] @Image1 defines [PERSO, état]: preserve face, hair, body proportions and clothing exactly. @Image2 defines the [lieu]: preserve its layout, objects and lighting. @Image3 defines the product bottle: preserve its label, shape and colours exactly; at its real small size, smaller than her hand.
The images are references only: never show a sheet, grid, split panels or a grey studio background.
[STYLE] [une phrase qui nomme le médium, ex. 3D animated feature film, Pixar quality]. Vertical 9:16.
[SHOT] One single continuous shot, no cuts. [cadrage]. [mouvement de caméra nommé]. Constant natural movement from the first to the last frame, never still: breathing, blinking, small gestures.
Action: [un geste, décrit du début à la fin, avec quelle main].
[GARDE-FOUS du plan, section 4]
Nobody speaks, all mouths stay closed. No new character enters the frame. No music. No subtitles, no added text.
```

### 2b. Avec frame de départ (`start_image` seule, aucune autre référence)

```
The video starts on the provided first frame. Keep the characters, outfits, bottle, set and framing exactly as the start image. One single continuous shot, no cuts. [mouvement de caméra]. Constant natural movement from the first to the last frame, never still.
Action: [geste]. [GARDE-FOUS]. Nobody speaks, all mouths stay closed. No music. No subtitles, no added text.
```

### 2c. Clip long d'ambiance (15 à 30 s, rien de précis ne doit s'y passer)

```
[ASSET ROLES …] The sheets are references only: never show a sheet, grid, split panels or a grey studio background.
STYLE: […], vertical 9:16, hard cuts exactly at the timecodes, constant natural movement in every shot. Silent: no music, no speech, no subtitles, no logos.
SHOTS: Shot 1 (0-4s): … Shot 2 (4-9s): … Shot 3 (9-15s): …
```
Un perso qui dérive ou revient à son état « avant » dans un multi-plans : isoler le plan critique en clip unique.

## 3. Clips parlés (Muse Video 2)

### 3a. Perso stylisé

```
[ASSET ROLES]
@Image1 defines [PERSO]; preserve face, hairstyle, body proportions and clothing exactly.
@Image2 defines the [lieu]; preserve its layout and lighting.
@Image3 defines the product bottle; preserve its label, shape and colours exactly; it fits in one hand.
@Audio1 is [PERSO]'s voice.
[STYLE] […]. Vertical 9:16. One single continuous shot, no cuts. [mouvement de caméra nommé].
[SHOT] [action physique, un geste]. [jeu : ce que fait le corps avant et pendant la réplique].
[DIALOGUE] [PERSO], in the voice from @Audio1 (same timbre, age and warmth), says in everyday spoken French from France, the way a real person talks, [intention], exactly once, with no repeated words, pronouncing every word clearly including the last one, finished before second [N]: "[réplique]"
After the line [PERSO]'s mouth closes and [she] keeps the same gaze and place until the last frame, breathing, eyes alive; no new gesture.
[SOUND] Only this line is spoken, by one voice, once. Quiet ambience of [lieu]. The brand name Lynaé is pronounced "li-na-É". No music. No subtitles, no on-screen text, no captions.
```
`[N]` = nombre de mots ÷ 2,5, arrondi au-dessus, + 1. Frame de départ : `@Image1 is the opening frame: the video opens exactly on @Image1`, les autres rôles décalés d'un cran.

### 3b. Humain réaliste (UGC, témoignage, expert)

```
[ASSET ROLES] @Image1 defines [NOM]: preserve face, hair, glasses and clothing exactly. @Image2 defines the room. @Image3 defines the product bottle (label facing the camera, fits in one hand). @Audio1 is [NOM]'s voice.
In a single continuous shot, no scene cuts.
LOOK: Real selfie phone footage filmed at arm's length, handheld with a slight natural shake, natural skin texture, no filter. Everything stays entirely natural.
PERSON: [NOM], [âge], [tenue], [où elle est, ce qu'elle tient]. Exactly two hands, five fingers each. [NOM] is the only person who speaks.
ACTION: [un geste : quelle main, d'où il part, où il finit]. She blinks, breathes, tilts her head slightly; her eyes stay on the lens with one brief glance away. She starts speaking in the first half second.
LINE: [NOM], in the voice from @Audio1, says to the camera in everyday spoken French from France, standard metropolitan accent, absolutely not Québécois, exactly once, with no repeated words, finished before second [N]: "…"
After the line her mouth closes and she stays in the emotion, breathing, until the last frame.
AUDIO: Only this line is spoken. Quiet room tone of [lieu]. No music. No subtitles, no on-screen text, no captions.
```
Plans qui doivent raccorder (oui / non, avant / après) : `locked-off camera on a tripod: absolutely no zoom, no push-in; the framing stays exactly identical`.

### 3c. Drama (plusieurs persos dans le même lieu)

Blocs dans cet ordre : `ASSET ROLES`, `CONTEXT` (qui est qui), `CAST` (chaque nom relié à ce qu'on voit : tenue, place, de dos ou de face, objets à leur taille réelle ; `In frame only: CLAIRE and MARC. Each character appears once; no one else enters the frame.` ; `The camera stays on the [window] side of the room: CLAIRE holds screen right, MARC screen left.`), `EYELINES` (`MARC keeps his eyes on CLAIRE in the left foreground the whole time; he never looks at the camera`), `SHOT` (geste + phrase de lumière du lieu recopiée mot pour mot), la réplique (`[PERSO], in the voice from @AudioN, says…`), `AUDIO` (`Only this line is spoken, once. Natural sounds of the room only: [le son de l'action visible]. No added sound effects: no whoosh, no impact hit, no riser. No music. No subtitles, no on-screen text`).
- **Une seule bouche visible** : celui à qui on parle est de dos en amorce floue ; tout autre perso visible : `[NOM] does not speak; his lips stay sealed the whole clip; he only reacts`.
- Deux répliques dans un même clip (rare) : `SEQUENCE: First CLAIRE says "…". Then MARC answers "…". Only these two lines are spoken, one voice at a time.`

### 3d. Un perso chante une ligne de la chanson (non testé : essai de 4 s d'abord)

`@Audio1 is the exact sung passage. [PERSO] sings along to @Audio1, lips and jaw in perfect sync with every sung syllable, mouth closed when the audio is silent. Only the voice of @Audio1, unchanged.` Ne pas recopier les paroles dans le prompt.

## 4. Garde-fous à piocher (ajouter ceux du défaut à éviter)

| Risque | Formulation |
|---|---|
| Flacon | `The bottle keeps exactly the same shape, size and label; the label text never changes, never morphs, and stays facing the camera.` · `at its real small size: a small 60 mL dropper bottle, shorter than her hand` · `Exactly one bottle; no second bottle appears; it never changes hands, never disappears` · `fingers never cover the label` |
| Flacon qu'on secoue ou qui bouge vite | `label turned away from the camera` (le texte ne peut alors pas morpher) |
| Flacon interdit dans ce plan | `No bottle, no flask, no dropper anywhere in the frame.` |
| Produit qui a l'air collé | `same grain and softness as the rest of the image; her fingers' shadows fall on the label` ; ou changer la mise en scène : le flacon **sort** d'une poche ou d'un sac dans le clip |
| Texte, écran, étiquette | `The screen text never changes, never morphs, no scrolling; letters are never replaced by other letters.` · `It is always "3 plantes", never "4".` · `The phone stays seen from the front, screen facing the camera the whole time.` |
| Texte parasite | `The image stays clean: no letters or words ever appear on screen.` · `All boxes stay plain brown cardboard with no writing.` · enseigne : `a plain dark sign with no letters at all` |
| Élément porteur de texte qui tourne | `it pulses, it does not rotate` |
| Corps | `keeps exactly the same body as the start image for the whole clip` · `widens sideways, never forward into a round ball, never looks pregnant` · `never obese, never caricatural` · `her face never becomes younger or rounder` · `never a bodybuilder, no bulging muscles, no visible abs` · `nothing inflates, no motion lines` · `the neck stays exactly as it is` |
| État cible (avant / après) | donner **l'image de cet état** en référence plutôt qu'un adjectif plus fort |
| Mains | `Exactly two hands, five fingers each, both attached to the two sleeves; no other hand ever appears.` · gros plan : `exactly one hand` |
| Personnes | `Exactly [N] people, the same [N], stay in place the whole time; nobody else ever appears.` · figurants : `background people never copy the face or hair of a main character` |
| Caméra | `Locked static camera, no zoom, no pan: the framing stays exactly as the start image.` · `The camera never jumps; it only moves the way a hand moves.` · `it never pulls back and never widens` |
| Clip figé | `Constant movement from the first to the last frame, never still, never frozen.` + une action secondaire (respire, cligne, vapeur, neige) |
| Action en retard ou ratée | `Within the first half second, [action] with a clear impact.` · timecode : `From the start until 2.3 seconds she stays still. At 2.3 seconds she …` · position géométrique : `directly above the center of the YELLOW cup, just above its rim` |
| Objet tenu | `She grips [objet] from the first to the last frame and never lets go; it never floats.` · `[objet] is a solid object: it never vanishes, never fades, never shrinks.` |
| Lévitation | `one foot stays planted on the floor` |
| Bouche des muets | `Nobody speaks or sings: mouths stay closed and jaws never move.` |
| Regard | `looks slightly off-camera at [X], never into the lens` · ou `looks straight into the lens the whole time` |
| Fin de plan | `After the line she keeps the same gaze and place until the last frame, breathing, eyes alive; no new gesture.` |
| Accessoire qui fuit d'une scène à l'autre | le nier explicitement : `She has no chewing gum: nothing in her mouth.` |
| Contamination entre références | exception nommée : `all characters wear [X], except YASSINE who keeps his exact face` ; périmètre : `the soldiers only appear in the street shots` |
| Prononciation | `The brand name Lynaé is pronounced "li-na-É".` · noms propres : `Hashimoto pronounced a-chi-mo-to` |

## 5. Refus NSFW : reformuler, ne pas insister

On relance **au plus une fois à l'identique** (une part des refus est aléatoire), sinon on reformule le texte, pas le style.

| Déclencheur constaté | Reformulation qui est passée |
|---|---|
| Enfant à l'écran, surtout s'il parle ; enfant au lit, enfant + corps d'adulte | enfant muet + voix off ; scinder la réplique et réattribuer la partie sensible ; `A wholesome family scene` ne suffit pas seul |
| « ménopause », « hormones » dans une réplique | reformuler la réplique (sans le mot), ou phrase en voix off |
| Lit, silhouettes sous un drap | métaphore, autre lieu (canapé, cuisine) |
| Ventre ou bourrelets nus pétris, « fat rolls… jiggle » | `silicone display mannequin… kneads it like dough` ; vêtement près du corps : `simple grey fitted t-shirt` |
| Torse nu d'homme (« shirtless », « chest jiggles ») | l'effet passe sur le vêtement : `his shirt front wobbles` ; supprimer « shirtless » |
| « sagging chest », poitrine | `shirt stays fully buttoned`, `covers the chest completely` |
| Corps féminin pointé du doigt, gros plan ventre / cuisses, « cellulite » écrit | pointer une zone neutre (joue, épaule) ; `dimpled orange-peel skin texture` ; recadrer ; séparer en deux plans |
| Silhouette féminine + créature dans le même plan | deux plans séparés |
| Corps translucide, hologramme, coupe anatomique, objet qui presse sur une coupe | `a network of thin glowing lines`, macro de vaisseaux sans corps ; faire porter le problème par un geste et un objet du quotidien |
| Pipette « under her tongue », « dark liquid » | `small herbal dropper pipette… herbal extract`, gouttes dans un verre d'eau |
| Coups de poing, violence, menace | `No blood`, `A wholesome family comedy-drama, nothing violent`, adoucir la ligne |
| « arnaquer », « counterfeit », geste de « warning » | autre mot (« se faire avoir ») ; geste neutre |
| Mari méprisant, « contempt », « looks her up and down », femme en larmes + homme au premier plan | `a quiet dramatic conversation between a husband and wife` ; enlever ces mots |
| CTA court seul (« Cliquez maintenant sur le lien… ») | le fusionner avec l'offre dans une phrase plus longue |
| Consultation médicale | `friendly herbal wellness consultation` |
| Tribunal, conflit | `A calm professional courtroom scene from a family film` |

Après deux reformulations refusées : changer d'approche (plan muet + voix off, autre mise en scène, autre lieu), sans dépasser le plafond de prises (references/qa.md).
