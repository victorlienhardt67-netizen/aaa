# Analyse des créas Lynae — Lot 2 (14 projets Higgsfield)

Méthode : lecture seule (aucune génération ni modification). Pour chaque projet : get_project_asset_summary (total, vidéos, nsfw/failed, par modèle), list_project_assets (1res et dernières pages vidéo et image), puis lecture d'environ 5 à 15 prompts ciblés (versions successives d'un même plan, générations bloquées, premiers et derniers lots). Les comptes d'images sont approximatifs quand une seule page a été listée. [O] = observé ; [D]/*Déduit* = inféré en comparant les versions.

## 1. C-NATURO-PIPETTE-3ZONES (0df9b52e)
- **Type** : UGC réaliste « naturopathe en labo » (homme ~45 ans, blouse blanche) + patiente 58 ans ; hooks en question off-caméra (« Est-ce que ça fait dégonfler les jambes/bras/ventre/visage quand on n'a plus de thyroïde / a Hashimoto / n'a plus ses règles… ? ») puis body face caméra ; version IT incluse.
- **Chiffres (observé)** : 286 assets = 179 vidéos, ~105 images, 2 audios. Vidéo : gemini_omni_flash_1_2 = 161, kling4_0 = 15, hf_mult_replace_object_flash (Genjutsu) = 3. Images : nano_banana_pro = 60, nano_banana_flash ≈ 45. **14 générations bloquées « nsfw »**. Aucune review/like. 14→16 déc.
- **Moteurs** : Gemini Omni Flash pour tout plan parlé (voix générée nativement dans le clip, FR puis IT) ; Kling 4.0 pour les inserts muets (gouttes dans l'eau, verser la carafe) ; Genjutsu replace-object pour traduire les étiquettes des bocaux (IT).
- **Plans** : ~10-12 plans finaux, mais beaucoup de variantes de hook (4 zones × ~5 formulations) → taux de reprise brut ≈ 179/12 ≈ 15, réel (hors variantes de hook) estimé 3-5 par plan.
- **Reprise clé – filtre NSFW** (observé) : le plan « Oui » + pipette a été bloqué nsfw avec « slips its tip under her tongue, squeezes the black bulb once » / « slips the pipette under her tongue, squeezes » + « very dark brown liquid ». Version suivante passée : « small **herbal** dropper pipette (… dark brown **herbal extract**) », « friendly **herbal wellness** consultation », « **practitioner / patient** », « takes a few herbal drops on her tongue ». → Déduit : le vocabulaire « liquide très foncé + sous la langue + presser » est lu comme drogue ; il faut nommer « herbal » et un cadre bien-être.
- **Reprise – timing** : ajout « Fast, lively pacing: everything happens within the first two seconds » et « The pipette is under her tongue before 1.5 seconds » → l'action démarrait trop tard.
- **Images (corrections)** : corps de la patiente « never pregnant-looking, never obese » (répété partout) ; passage flash→pro avec description plus forte (« big soft rounded belly… rolls over the waistband ») = ventre pas assez visible ; puis « t-shirt is now a normal length that covers her belly » = t-shirt devenu crop-top. Composite : « Image 1 is the background plate… Do not add, remove or move any object », « exactly two hands, five fingers each », « No text other than the jar labels ».
- **Formulations récurrentes (vidéo)** : bloc fixe `Use the image as the opening frame. In a single continuous shot, no scene cuts.` / `LOOK: Real phone footage filmed by an ordinary person, handheld with a slight natural shake…` / `VOICE: …ordinary French man of about 45, not an actor and not a voice-over… Everyday spoken French from France, standard Parisian accent.` / `LINE: … exactly once, with no repeated words, finished before the 5th second: « … »` / `AUDIO: Only this line is spoken. Quiet room tone… No music. No subtitles, no on-screen text, no captions.` ; prononciation : « The brand name Lynaé is pronounced 'li-na-É' », « THE is the English word 'the', pronounced 'zee' » ; « Nothing on the bench moves » ; « No bottle ever appears ».
- **Inserts Kling** : « Keep the framing, hands, objects and labels exactly as the start image; labels never change or morph. Constant gentle movement from the first to the last frame. Silent. »
- **Traduction (observé)** : plans parlés regénérés entièrement en IT dans Gemini (« Everyday spoken Italian from Italy, neutral standard Italian accent, no regional accent ») ; étiquettes traduites en vidéo par replace-object : « Replace the three glass jars… Their kraft labels read… Keep the man, his face, his mouth movements… exactly as in the source video ».

## 2. C-TIMELINE-17-JOURS (20311a9c)
- **Type** : voix off + b-roll muet (tous les clips « Silent »), récit « timeline » de dégonflement ; styles mixtes : perso 3D « animated feature film » (femme ~50 ans, taches de rousseur, sweat zippé vert pétrole), plans smartphone photoréalistes (miroir), animations « 3D medical » (vaisseaux lymphatiques, mannequin givré), insert flacon.
- **Chiffres (observé)** : 75 assets = 31 vidéos (100 % kling3_0), ~44 images (nano_banana_flash), 0 audio. 2 générations nsfw/failed. Tout fait le 9 déc. en ~20 min (batchs parallèles). Aucune review/like.
- **Plans** : ~14 plans finaux → reprise ≈ 31/14 ≈ 2,2 en vidéo ; images ≈ 3 par plan (frames + retouches).
- **Reprises notables (observé → déduit)** :
  - NSFW Kling sur l'anim médicale « the pink tissue relaxes and gently deflates… No organs appear » (frame : mannequin dont le ventre rougeoie). Correction image : « frosted-glass anatomical mannequin… **wearing a simple grey fitted t-shirt** », « glow… like warm light seen through fabric, **with no shape and no outline of any organ** » ; prompt vidéo relancé : « the mannequin **in its grey t-shirt** », « gently flattens ». → torse nu / organe ressemblant à un sein = filtre ; habiller le mannequin.
  - « The hoodie stays zipped closed the whole time » → le sweat s'ouvrait pendant le clip.
  - « Slow push-in » → « **Energetic fast push-in from the first frame**, constant movement » (2e vague) → clips jugés trop mous/statiques.
  - Image : « her belly is much less round… **clearly not pregnant** » ; « Softly rounded belly, never pregnant-looking » → ventre gonflé = femme enceinte (défaut récurrent).
  - Image : « the anatomical poster… **no words, no labels, no title at all. No text anywhere** » + flacon « rotated a quarter turn… no readable writing » → texte parasite/faux texte sur affiche et flacon.
  - Flacon réel : « replaced by the real product <<<id>>>… label… facing the camera, fully readable… **The label must stay exactly as on the product, never modified** » ; en vidéo : « The amber bottle… stays perfectly still, its label never changes, never morphs ».
- **Structure Kling qui revient (mot pour mot)** : `[Style]. Keep the [character/woman, mirror] and framing exactly as the start image. Constant movement from the first to the last frame, never still. [Mouvement caméra]. Action: … Silent. No subtitles, no added text.` + « Feet stay planted » pour le perso 3D.
- **Persos** : 1 perso 3D décliné par « Keep the 3D animated character from image 1 (same face, freckles, …) » ; pas d'options multiples observées dans l'échantillon.

## 3. C-DE-CA-A-CA (2cdc048c)
- **Type** : UGC réaliste « infirmière 52 ans » face caméra (bureau à domicile + plans sur fond vert pour incrustation) ; démonstration avec 2 bustes/mannequins silicone (gonflé vs mince : « de ça… à ça… en trente jours ») ; inserts muets (yaourt, gélules, livre) ; capture de page produit traduite en IT.
- **Chiffres (observé)** : 175 assets = 85 vidéos, ~90 images. Vidéo : gemini_omni_flash_1_2 (parlé, majorité) + kling3_0 (inserts muets, au moins 4). Images : nano_banana_3. **15 générations nsfw**. 15→16 déc.
- **Plans** : ~15-18 plans finaux → reprise vidéo ≈ 5 par plan (dont ~1 sur 6 bloquée par le filtre).
- **Reprise clé – NSFW sur la démo des bustes** (observé) : bloqués : « a puffy soft silicone **torso with fat rolls** », « squeezes the soft belly rolls… **squash and jiggle like real fat** », « her fingers **sink into the soft belly fat** ». Passé : « a puffy **silicone display mannequin** at left and a slim silicone display mannequin at right », « kneads its soft **waist roll** … like dough », « The mannequins never move from their place ». → Déduit : « torso » + « fat » + mains qui pétrissent = contenu corporel sexualisé pour le filtre ; parler d'objet (« display mannequin », « like dough »).
- **NSFW sur le CTA** (observé) : 3 essais bloqués de « Donc si vous voulez pas perdre votre offre... Profitez-en maintenant et cliquez en bas ! » (avec flacon près du visage) ; passé avec la ligne raccourcie « Profitez-en maintenant et cliquez en bas ! » et prompt plus court. Déduit (incertain) : faux positifs aléatoires du filtre Gemini ; raccourcir/simplifier et relancer.
- **Accent** (observé) : v1 « standard Parisian accent » → ensuite systématiquement « ACCENT: **pure Parisian French from France, no Québécois or Canadian accent** » → la voix générée partait en accent québécois.
- **Objets qui bougent/se dupliquent** : « **Exactly two** silicone display mannequins… **no other mannequin ever appears and they never move** », « The camera stays still ». Image : « at exactly the same small size as in image 1 (about 35 cm tall…) » → dérive d'échelle des bustes.
- **Mains** : « Exactly two arms, two hands » ; « The bottle stays in her right hand from the first to the last frame… no second bottle appears » → flacon qui change de main / se dédouble.
- **Fond vert** : « The background stays a flat pure green the whole time, **no shadow on it** ».
- **Frames de départ** : toujours « mouth closed » (frame neutre avant lip-sync) ; composition multi-références « the person is the nurse of image 2… the room is… image 3… torso of image 4… ».
- **Traduction IT d'une capture de site** : « Only translate every French text… no French words left », puis correctif « it must read "DRENANTE LINFATICO LYNAE®" (**DRENANTE, not DRAINANTE**)… Change nothing else, including the text on the bottle » → fautes d'orthographe dans le texte traduit par l'image.
- **Kling inserts** : « Keep the book, its title text… exactly as the start image; **the text never changes** ».

## 4. C179-NACHETE-PAS-AMAZON (4a8b1f2d)
- **Type** : voix off + b-roll photoréaliste muet (POV entrepôt, quai de chargement, poste d'emballage, labo) : « n'achète pas sur Amazon » = contrefaçons vs vrai flacon Lynae ; métaphore des flacons-marionnettes.
- **Chiffres (observé)** : 85 assets = 31 vidéos (100 % kling3_0), ~54 images (nano_banana_flash). 0 nsfw/failed. 2 vagues le 11 déc. (04:55 puis 05:13).
- **Plans** : ~12 plans → reprise vidéo ≈ 2,5 ; la 2e vague refait 7 plans d'un coup.
- **Reprise clé – changement d'accessoire (observé)** : vague 1 = contrefaçons en « white plastic bottle » avec « crooked off-white paper sticker… which stays the same plain sticker the whole time » (l'autocollant se transformait). Vague 2 : toutes les frames refaites en Keep-image-1 « Only replace the white plastic bottle… with a small amber glass bottle of a competing lymphatic drainage product… cream label… DRAINAGE LYMPHATIQUE… **its brand name smudged and unreadable**, label slightly crooked », puis clips relancés. Déduit : la contrefaçon devait ressembler au vrai produit (crédibilité) et ne porter aucune marque lisible.
- **Texte parasite** : « Remove the bay number sign; **no readable words anywhere** ».
- **Comptage d'objets** : « **Exactly three bottles**, labels never morph », « **Exactly three plants** » → objets qui se multiplient.
- **Fin de clip** : « Constant movement **until the very end**… ending on the sealed box » → clip qui se fige avant la fin.
- **Structure Kling (identique au projet 2)** : `Photorealistic handheld [first-person] footage at/in [lieu]. Keep the scene, gloves and both bottles exactly as the start image. Constant movement, never still. [caméra]. Action: … Both labels never change, never morph. Silent. No subtitles, no added text.`
- **Produit** : vrai flacon Lynae « teal label » tenu face caméra (« holds the teal-label bottle still and steady facing the camera »), le faux « tilts… to show its crooked label ».

## 5. C-EXCUSES-OFFRE-OUBLIEE (5c740290)
- **Type** : conte 3D stylisé « village de fées » (persos à peau verte translucide « jelly-like », plantes-personnages chardon-marie / gaillet) + voix off ; offre/gratuités en fin (« all of this for free! »).
- **Chiffres (observé)** : 103 assets = 40 vidéos (100 % **magi_2**), ~63 images (nano_banana_flash). 0 nsfw/failed. Tout le 6 déc. : persos à 11:46, clips en 3 lots entre 12:01 et 12:03.
- **Plans** : ~20 plans ; les 40 clips sont lancés quasi simultanément → déduit : 2 prises par plan lancées d'office (pas de reprise séquentielle visible), choix au montage.
- **Moteur** : Magi 2 pour un clip stylisé muet **avec son d'ambiance natif** : chaque prompt finit par `Sound: soft kitchen ambience, a cup clink; no music, no speech, no voices.`
- **Persos (observé)** : fiches structurées identiques à chaque perso : `Images 1 and 2 show the exact animation style… Subject / Face / Eyes / Skin / Hair / Silhouette (… exactly two arms and two hands) / Wardrobe / Lighting: soft even studio light / Pose: neutral reference stance, front-facing, hands empty / Camera: 50mm straight on, full body with feet in frame / Background: flat neutral grey studio backdrop. No text.` ; style ancré sur une créa précédente (« Image 1 shows the animation style and how a plant becomes a calm character in this world ») ; âge forcé (« he clearly looks in his mid fifties »).
- **Garde-fous ajoutés dans les clips (déduits = défauts déjà vus)** : « **her face never becomes younger** » (rajeunissement pendant la transformation), « deflates until it is flat and soft, **no abs** » (abdos qui apparaissent), « the water stays clear with a faint golden swirl, **no ice** » (glaçons/eau colorée), « every label and the booklet never change, **nothing moves on the counter** », « The bottle stays still, label never changes ».
- **Structure Magi** : `Detailed stylized 3D animated feature film, golden light. Keep the character(s), product and framing exactly as the start image. Constant movement from the first to the last frame, never still. Slow push-in. Action: … Sound: …; no music, no speech. No subtitles, no added text.`

## 6. C-SAGE-MICRO-TROTTOIR (6ada1b3f)
- **Type** : faux micro-trottoir réaliste : femme 53 ans (micro bonnette noire) interroge un vieux sage chinois (~80 ans) dans une cour de temple ; dialogue plan par plan + inserts muets (ventre, colis, sortie des produits de la veste).
- **Chiffres (observé)** : 168 assets = 100 vidéos (gemini_omni_flash_1_2 = 82, kling3_0 = 18), ~68 images. 1 nsfw/failed. Tout le 9 déc. (03:51 → 05:30).
- **Plans** : ~20-25 répliques/plans → reprise ≈ 4 par plan parlé ; plusieurs lancements d'une même réplique avec **voix décrites différemment** (ex. « clear lively voice, curious, a little self-mocking » vs « low, slightly husky voice, weary… she sighs before speaking ») = casting de voix par variantes de prompt.
- **Défauts corrigés (observé → déduit)** :
  - Accent : « Standard Parisian accent from France, **absolutely not Canadian or Quebec** » ; « born and raised in Paris ». Vieil homme : « never deep, never booming… correct French with a light Chinese accent, **never caricatural** ».
  - Mauvais locuteur : « The OLD MAN only listens: **his lips stay sealed the whole clip** » / « her lips stay sealed the whole clip (unless she laughs silently) » ; « AUDIO: Only this line is spoken, **by this one person** ».
  - Personnes en trop : « **Exactly these two people, each appears once; no one else enters the frame** ».
  - Caméra : « camera on a small tripod at eye level, steady… **no zoom, no push-in, no cut** » ; « the temple courtyard stays exactly the same ».
  - Produit qui apparaît trop tôt : « empty hands, nothing in his hands… **No product, no box, no bottle anywhere in this clip** ».
  - Produit qui disparaît/se duplique : « The box and the bottle stay in his hands from the first to the last frame, labels facing the camera, **never vanish, never duplicate**; every label keeps exactly the printed logo Lynae ».
  - Prononciation : « (Hashimoto pronounced a-chi-mo-to) », « She articulates clearly: "Ha-shi-mo-to" and "Lé-vo-ti-rox" », « The brand name Lynaé is pronounced "li-na-É" ».
  - Kling, objets qui se matérialisent : v1 « slowly pulls out a small teal box » → v2 « we see his hand disappear under the fabric… **Nothing appears out of thin air: every object comes out of the jacket** ».
  - Timing d'action : « At second 1.2 someone calls him from the camera side: he stops, turns… » (plan refait 2× avec trajectoire différente).
  - Colis : « the boxes stay still, labels never change, **same number of boxes** ».
- **Structure Gemini (dialogue à 2)** : `CAST: On the LEFT… On the RIGHT… Only these two people. [NOM] VOICE: … ACTION: … LINE: the [NOM] says…, exactly once, with no repeated words, finished before second N: « … » AUDIO: only this line is spoken, by this one person. Outdoor ambience… No music. No subtitles…`

## 7. C178-BUSTES-RECETTE-SOIR (8d51b1d8)
- **Type** : UGC réaliste « coach » homme ~40 ans, grosses lunettes noires, t-shirt gris, cuisine blanche ; démo avec 2 bustes silicone (gonflé / mince), recette du soir (gouttes de gaillet dans un mug d'eau), flacon Lynae tenu près de l'objectif.
- **Chiffres (observé)** : 144 assets = 100 vidéos (100 % gemini_omni_flash_1_2), ~44 images. **5 nsfw**. 10 déc., 07:00 → 08:26.
- **Plans** : ~15 répliques → reprise ≈ 6-7 par plan ; plusieurs répliques lancées avec 2 descriptions de voix (« natural low voice, slightly husky, calm… » vs « warm, quick and direct like a coach giving a tip to a friend ») = choix de voix par comparaison.
- **Reprise clé – accent (observé, escalade en 3 temps)** : 07:00 « standard Parisian accent, never Canadian, never Québécois » → 08:14 « ACCENT: pure Parisian French from France, no Québécois or Canadian accent » + « born and raised in Paris » → 08:26 bloc voix **rédigé en français** : « VOIX (en français) : un Parisien ordinaire de quarante ans… Accent parisien standard de France métropolitaine, **comme un animateur de radio parisien**. Aucun accent québécois, aucun accent canadien, aucun accent du Sud. » Déduit : l'accent québécois revenait malgré la consigne anglaise ; décrire la voix en français + référence « animateur radio parisien » a été la dernière tentative.
- **Prononciation d'un mot anglais (observé)** : 08:16 graphie phonétique « c'est **zeu** plante… "zeu" starts with a clear buzzing Z sound » → 08:26 retour à « THE » + « Le mot THE est l'article anglais "the", prononcé à l'anglaise, appuyé avec un petit sourire ». Déduit : la graphie phonétique ne suffisait pas/sonnait faux.
- **NSFW (observé)** : 2 bloqués avec « soft silicone torso with a belly of fat rolls… he kneads the soft belly, the fat rolls fold and wobble » ; d'autres prises quasi identiques passent → filtre en partie aléatoire, mais « torso + fat rolls + kneads » = déclencheur récurrent (cf. projet 3, corrigé en « display mannequin »).
- **Objets** : « The torsos never move or change shape » ; « the bottle stays still in his right hand, **same size**, label never changes » ; « The pipette never leaves his hand » ; « The medicine box stays still, its text never changes ».
- **Formulations** : « less polished », « Consider micro-detail, expression and timing; everything stays entirely natural », « unhurried but never slow », « He blinks, breathes, tilts his head slightly; his eyes stay on the lens ».

## 8. C-6-SEMAINES-FLACON-MYSTERE-MAGI2 (9e97ab8c)
- **Type** : pub « infographie » voix off : figurine en pâte/argile mate jaune **sans visage** + dessins au trait blanc lumineux sur fond sombre, packshot flacon (« premium product video »). Nom du projet = test du moteur Magi 2.
- **Chiffres (observé)** : 88 assets = 40 vidéos (100 % magi_2), ~48 images (nano_banana_flash). 0 nsfw. Tout le 1er déc. (images 03:27, clips 03:30 et 03:35).
- **Plans** : ~15-20 plans ; 2 vagues de clips à 5 min d'intervalle → ≈ 2 générations par plan.
- **Frames = retouches d'une référence (observé)** : « Edit image 1 and keep… identical. Only change: **remove the grid of squares, the dots and all the text at the top**, leaving plain empty dark background » → les frames partent de visuels existants (réf. de pub) nettoyés de leur texte.
- **Défaut corrigé – visage qui apparaît** : « his completely blank round yellow head with **NO eyes, NO mouth, NO nose, no face at all** » (image) ; en vidéo « Keep the faceless figurine (blank yellow head, no face) ».
- **Packshot** : « the label always faces the camera and its text never changes or morphs », « **The bottle does not rotate** », « with the empty dark space above it » (place pour le texte du montage).
- **Line-art** : « Lines stay thin and clean, no text » ; « Constant fast movement » pour les plans d'énergie vs « Very slow push-in » pour le produit.
- **Structure Magi (muet)** : `[Style]. Keep the [éléments] and the framing exactly as the start image. Constant gentle movement from the first to the last frame, never still. [Caméra]. Action: … Silent. No subtitles, no added text.`

## 9. C-FOUNDER-183-OBJECTIONS-TEST (a97f39a9)
- **Type** : UGC « fondatrice » (ANNE, 55 ans, cheveux gris, grosses lunettes noires, pull marine) qui répond aux objections face caméra dans ses locaux, affiche rouge au mur (« LYNAE, … ») + b-roll atelier (pesée de plantes, flacons). Projet « TEST » = **banc d'essai de moteurs**.
- **Chiffres (observé)** : 167 assets = 72 vidéos : gemini_omni_flash_1_2 = 33, wan2_7 + wan3_0 = 33, happy_wan = 5, hf_mult_replace_object_flash = 1 ; ~95 images ; 0 audio stocké ; 0 nsfw. 14 déc. 05:52 → 10:05, puis 16 déc. (version IT).
- **Comparatif moteurs (observé)** : à 05:52 la même scène est lancée simultanément en wan2_7, wan3_0 et gemini_omni → test A/B. Wan 2.7 est utilisé en **lip-sync sur audio de référence** (« lip-synced exactly to the reference audio ») ; Gemini génère la voix lui-même (bloc VOICE). Vers 09:35-09:43 nouvelle vague Wan 2.7 lip-sync réplique par réplique, puis 09:57-10:05 les **mêmes répliques refaites en Gemini** (dernières générations) → déduit : Gemini retenu pour le parlé, Wan/happy_wan pour le b-roll muet (« Real smartphone footage… Constant movement. Silent »).
- **Reprise clé – réplique trop longue (observé)** : v1 réplique unique de ~11 s « finished before the eleventh second » → v2 « fast and lively **with no pauses**… the whole line finished before the thirteenth second », « Only this line is spoken, **all the way to the last word 'arnaque'** », « holds the smile… until the last frame » → final : la tirade est **découpée en répliques de 2,5 à 6,5 s** (« finished before second 2.5 / 3.5 / 5.5 / 6.5 ») + « **She starts speaking in the first half second** ». Déduit : au-delà de ~8 s la fin de phrase était coupée/bâclée.
- **Débit** : « She talks at a brisk natural pace, the way a real person talks to a friend » (voix trop lente).
- **Flacon** : « holds **the same single dropper bottle**… The bottle never changes hands, never disappears, and no second bottle ever appears » ; position des mains imposée (« her left hand (on the right side of the picture) »).
- **Texte de décor** : « The red paper poster… and every letter of its white text stay exactly the same, sharp and fully visible for the whole clip; **she never moves in front of it**, and the camera does not move », puis « never walks or leans toward the poster ».
- **Traduction IT (observé)** : affiche traduite dans la vidéo par replace-object : « white bold capital text… "LYNAE," / "SOLO ACQUA" / "FRESCA". The text stays sharp and never changes… Keep the woman, her face, her mouth movements… exactly as in the source video ».
- **Caméra** : « phone on a small tripod, fixed framing » ; « no zoom, no pan, only a slight handheld shake ».

## 10. C-LE-COLONEL-ALBUM (b7cdcf7f)
**Observé.** 151 assets, tous créés le 14/12 entre 10:27 et 11:28 (prod en ~1 h). 48 vidéos : 26 gemini_omni_flash_1_2 (répliques face caméra) + 22 happy_wan (inserts muets) ; ~101 images (nano_banana_flash majoritaire, nano_banana_pro pour les plans produit, 1 essai chacun en cinematic_studio_2_5, seedream_v5_lite, gpt_image_2_6) ; 2 audio. 0 nsfw / 0 failed.
- Type : témoignage réaliste « phone on a tripod » d'un ancien colonel de la Légion (62 ans) dans un mess, + inserts top-down d'un album photo (mains, feutre rouge, stylo bleu) + b-roll bière/vin.
- Persos : fiches structurées (« Subject / Face / Silhouette / Wardrobe… no badge, no insignia / Pose: neutral reference stance… / Background: flat neutral grey studio backdrop. Candid realistic photo »), un second perso (sergent polonais) pour les photos d'album.
- **Plan produit en main = le plus repris** : à 10:53–11:03 le même plan « il tient le flacon » est relancé dans 4 moteurs image avec 4 poses différentes (tenu par le goulot « like a beer bottle », débouché à deux mains, poing fermé dessus, tendu vers l'objectif). Toutes les versions insistent sur l'intégration : « same grain and softness as the rest », « his fingers' shadows on it », « Noise and grain of a phone in low light everywhere, including on the bottle », « Real 60 mL size, smaller than his hand ». *Déduit* : défaut = flacon qui fait « collé/détouré », trop net ou trop grand.
- Solution finale (pro, 11:03) : édition « Edit image 1 and keep it identical… Only change: there is no bottle anymore. His right hand… slipping under the pocket flap » → le flacon sort de la poche dans le clip (évite le produit incrusté dans la frame de départ).
- Gemini : réplique 3–9 s, « finished before the Nth second », voix décrite (« smoked for years… deep rough low voice… Everyday spoken French from France, standard accent »), room tone précis (« a glass clinking once far away »), « after the line he keeps his eyes on the lens, still breathing, eyes alive » (évite le figé en fin de clip).
- Évolution du bloc LINE entre 10:59 et 11:06 : « each sentence said only one time » → « **each word said only one time, nothing repeated, nothing added after the last word** ». *Déduit* : Gemini répétait/ajoutait des mots en fin de réplique.
- Happy Wan inserts : template unique « Top-down static camera locked above the album… never move and never change; text never morphs. Only the colonel's real hand moves… with its real shadow on the page… Silent. Action: … » ; écriture/dessin « the ink appearing exactly where the tip passes ». ~12 inserts lancés en 10 s (1 prise chacun puis ~2e vague à 11:27) → taux ≈ 1,5–2.
- Unboxing : « the bottles, their labels and the two red OFFERT stickers never move and never change ».
- Gestes complexes décrits main par main : « His left hand keeps holding the bottle… the bottle stays in his left hand » ; « right hand lets go of the cap, takes the handle of the beer mug ».

## 11. C-ABRIBUS-NUIT-MENOPAUSE (cfdd19d9)
**Observé.** Seulement 2 assets : 2 vidéos **seedance_2_5** lancées à la même seconde (06/12 04:50) avec un prompt identique, 0 image, 0 nsfw. Les frames et références (poster, flacon, panneau LED) ont été générées ailleurs ou uploadées hors de ce projet. *Déduit* : c'est un test « oneshot 20 s » avec 2 prises parallèles, sans retake visible ici.
- Type : faux « OOH animé » (écran d'abribus de nuit filmé à l'iPhone) qui joue l'annonce Lynae, plan-séquence unique de 20 s.
- Structure du prompt : style caméra (« Real vertical iPhone video filmed handheld at night… no stabilisation, no colour grading. One single continuous take, no cuts »), puis « THE SCREEN CONTENT is exactly the poster reference image… Its texts are exactly: … » (tous les textes listés entre guillemets), puis une **timeline à la seconde** (« 0-4 s / 4-8 s / 8-11 s / 11-14 s / 14-20 s »), puis « Sound: … No voice, no speech, no music ».
- Garde-fous texte : « Texts never change, never morph, never scroll, letters are never replaced by other letters » ; exposition : « Exposure is set on the screen: no blown-out white, every letter stays sharp and readable ».
- Réalisme : un passant qui traverse (« without looking at it »), le bus qui freine en son, un doigt qui tape le bouton à 15,3 s (« wedding ring, nude nail polish, camel coat sleeve »), « No real brand logos on the shelter ».
- Plusieurs références dans un seul appel (poster, flacon, panneau LED), chacune nommée (« the bottle reference image », « the LED sign reference image »).
- *Déduit* : Seedance 2.5 sert ici à faire un long plan unique de 20 s avec du texte lisible animé. C'est le seul projet du lot qui l'utilise, il n'y a donc pas de données de retake.

## 12. C-GARDE-DE-LUCAS (e1911560)
**Observé.** C'est le plus gros projet du lot : 652 assets. 315 vidéos : 265 gemini_omni_flash_1_2, 49 kling3_0 et 1 replace_object (version IT du 17/12). ~337 images, en majorité nano_banana_flash. 16 nsfw (11 vidéos Gemini, 5 images flash) et 0 failed. Prod sur 2 sessions (01/12 13:55→15:20 puis 02/12 02:00→03:14), traduction IT le 17/12.
- **Type** : drama en 3D stylisée façon film d'animation (garde d'enfant au tribunal). Personnages : Lucas, 9 ans, son père Stéphane en surpoids, la mère Vanessa, son copain, l'avocat Bastien et une avocate. La voix off explique que « ton bide c'est surtout de l'eau ».
- **Méthode « remake » d'une pub de référence US** : chaque frame est une édition d'une frame source (« Edit image 1, a frame from a stylized 3D animated feature film. Keep exactly its framing, camera angle, composition, poses… »). Le prompt dit quel perso remplace qui (« Replaces the big man in the blue polo of image 1 ») et francise tout (« Any American element becomes French (no US flag, no American porch houses, no English text, no brand logos). Erase all subtitles… no face from image 1 remains »).
- **Fiches perso** : 16 images créées en 25 s à 13:55 (≥ 2 propositions par perso). Elles s'appuient sur une ref de style : « Image 1 is a STYLE reference only… Draw a completely different woman, not anyone in image 1 ». Le gabarit Subject/Face/Eyes/Skin/Silhouette/Wardrobe/Pose/Camera/Background est le même que dans les autres projets.
- **Défauts de parole observés, avec leur correctif** :
  - répétition, corrigée par « Say the sentence one single time and stop right after the last word « l'âge ». Never repeat any part of it. » ;
  - dernier mot avalé, corrigé par « pronouncing every word clearly including the last one » ;
  - non-locuteurs qui bougent les lèvres, corrigé par « The father does not speak, mouth stays closed. The boy does not speak, mouth stays closed » ;
  - regard caméra, corrigé par « keeps his eyes on the father the whole time and never looks at the camera » ;
  - fin de clip figée ou geste parasite, corrigé par « keeps the same gaze and place until the last frame, breathing, eyes alive; no new gesture ».
- **Accent** : « standard metropolitan Parisian accent, absolutely not Québécois, not Canadian French » est présent sur 100 % des prompts parlés lus.
- **Accessoire qui déborde** : le chewing-gum de Vanessa réapparaît dans des scènes où il n'a rien à faire. Le correctif est « She has no chewing gum: no bubble ever appears, nothing in her mouth ».
- **Voix enfant** : « a real nine-year-old French boy, not a voice actor and not an adult imitating a child ». Réplique longue de 13 s acceptée (« finished before second 13 »).
- **NSFW** :
  - *Déduit* : le filtre est beaucoup plus sensible avec un enfant à l'écran. Ont été bloqués « she swallows… he slides his feet under the bench » (Gemini muet), le gros plan de l'avocate « Pas un centime n'est arrivé jusqu'à l'enfant » et l'image de la cantine « boy… with NO tray… hands on his lap ».
  - Le même prompt Vanessa a été bloqué une fois puis accepté (part d'aléatoire).
- **Kling 3.0 (inserts muets)** :
  - Gabarit : « Keep the drawing, characters, outfits, setting and framing exactly as the start image… Constant natural movement from the first to the last frame, never still; one slow camera move. Nobody speaks, all mouths stay closed. No new character enters. Silent. »
  - Usage start + end frame : « stops… exactly as in the end image ».
- **Version IT** : un seul replace_object sur un clip à 2 plans (« Keep the cut between the two shots… replace the sign… "SCUOLA PRIMARIA"… the Italian… flag »).
- **Taux de reprise** (*déduit*) : 265 Gemini pour une quarantaine de répliques, soit ≈ 5–6 prises par réplique, le plus haut du lot.

## 13. C-FEU-ROUGE-MENOPAUSE (eb79374b)
**Observé.** 8 assets créés le 06/12 entre 05:08 et 05:14 : 6 images nano_banana_flash et 2 vidéos seedance_2_5 lancées en parallèle avec le même prompt. 0 nsfw. C'est la suite directe d'ABRIBUS : même nuit, ~25 min plus tard, même gabarit.
- Type : faux OOH, « panneau numérique filmé depuis le siège passager à un feu rouge », plan-séquence de 20 s, sans voix, avec sound design natif.
- **Itérations de la frame de départ (4 étapes, toutes observées)** :
  1. 2 générations identiques, avec un panneau qui fait « about half of the frame height ».
  2. Réécriture avec cadrage en pourcentages et position caméra explicite : « FRONT PASSENGER SEAT (right side)… fills about 60 percent of the frame height and 65 percent of the frame width » et « Nobody holds a phone in the frame ». *Déduit* : le panneau était trop petit, la caméra n'était pas du bon côté et un téléphone apparaissait dans le champ.
  3. Retouche ciblée : « Edit image 1. Keep image 1 exactly identical… Change only two things: the orange digital clock… now reads "23:12"… the shop sign… becomes a plain dark sign with no letters at all. Nothing else changes. » *Déduit* : l'horloge était fausse et une enseigne était lisible.
  4. Frame finale : on **vide l'écran** (« the billboard screen is now plain blank, glowing bright cream-white, with no picture and no text at all ») et on ajoute la pluie sur le pare-brise. C'est Seedance qui fait apparaître le poster depuis la référence : la frame de départ ne contient pas le texte, il est fourni par l'image de réf.
- Prompt vidéo : même structure que pour ABRIBUS (style caméra → « THE BILLBOARD CONTENT is exactly the poster reference image… Its texts are exactly: … » → timeline 0-4/4-8/8-11/11-14/14-20 s → Sound). Les événements sont placés au dixième de seconde (« at 0.3 s the wiper sweeps », « at 15.3 s her thumb… presses the window switch », « At 18.3 s the traffic light turns green »).
- Garde-fou de contenu ajouté par rapport à ABRIBUS : « **It is always "3 plantes", never "4"** ». *Déduit* : le moteur avait modifié un chiffre du poster, donc il faut verrouiller explicitement chaque chiffre sensible.
- « The car stays still until 19 s » empêche le mouvement prématuré ; « No brand logos on the car or in the street ».
- Taux de reprise vidéo : 1 lot de 2 prises, sans relance visible.

## 14. C-ECRAN-EN-FACE (f6f0fe16)
**Observé.** 7 assets, tous créés le 06/12 entre 05:30 et 05:33 : 5 images nano_banana_flash et 2 vidéos seedance_2_5 (2 prises parallèles du même prompt). 0 nsfw. C'est le 3e et dernier projet de la série « OOH de nuit » (après ABRIBUS et FEU-ROUGE) : le pipeline était rodé et la prod a pris 3 minutes.
- **Type** : écran LED géant sur la façade d'en face, filmé à l'iPhone depuis la fenêtre d'un salon. Plan-séquence de 20 s, sans voix, offre « 2 ACHETÉS 1 OFFERT ».
- **Pipeline images (ordre observé)** :
  1. Plans de décor générés en double, avec cadrage chiffré dès le 1er essai (« fills about 60 percent of the frame height and 65 percent of the frame width »), ce qui reprend l'apprentissage de FEU-ROUGE.
  2. Plan secondaire (horloge du micro-ondes « 23:12 ») corrigé par édition : « the camera is closer… the microwave fills the middle of the frame… clearly reads "23:12" in large green digits ». *Déduit* : l'affichage était trop petit ou illisible.
  3. Frame de départ obtenue par édition, qui vide l'écran et ajoute l'élément d'action : « Change only three things: the giant LED screen is now plain blank… a heavy dark grey velvet curtain is half drawn… a woman's hand holds the edge of the curtain ».
- **Prompt vidéo** : il reprend mot pour mot les blocs gagnants des deux projets précédents :
  - « Exposure is set on the screen: no blown-out white, every letter stays sharp and readable » ;
  - « Texts never change, never morph, never scroll, letters are never replaced by other letters. It is always "3 plantes", never "4" ».
- **Timeline et son** :
  - L'action démarre dans la 1re demi-seconde (« in the first half second her hand pulls the curtain sharply open »).
  - Un geste « preuve de réel » est placé à la seconde près (interrupteur à 15,3 s, la lampe s'éteint et les reflets disparaissent).
  - Un son est associé à chaque événement (« shhhk of curtain rings », « soft muffled boom through the glass each time "2 ACHETÉS"… slam in »).
- **Références multiples nommées** : poster, flacon et cuisine (« the kitchen reference image »).
- *Déduit* : le format « OOH animé » est une recette fixe et réutilisable. Elle tient en 1 décor, 1 édition « écran vide + élément d'action », 1 plan-insert de preuve (horloge 23:12), 1 vidéo Seedance de 20 s en 2 prises et 0 voix. C'est le format le moins cher du lot.

---

# Synthèse du lot 2 (14 projets, ~2 400 générations)

**Légende** : [O] = observé directement dans les prompts ou les métadonnées ; [D] = déduit par comparaison de versions successives (l'outil ne montre pas le rendu, donc le défaut est inféré à partir du correctif ajouté).

## Vue d'ensemble des moteurs [O]
- **Plans parlés** : gemini_omni_flash_1_2, avec voix native dans le clip. 9 projets sur 14, et 100 % des répliques à l'écran.
- **Inserts muets et b-roll** :
  - kling3_0 / kling4_0 dans 6 projets ;
  - happy_wan dans 2 projets, les plus récents (COLONEL, FOUNDER) ;
  - magi_2 pour les styles « figurine » et « village 3D », avec sons natifs « Sound: … ».
- **Plans-séquences de 20 s avec texte animé** (OOH) : seedance_2_5, dans 3 projets.
- **Traduction du texte dans la vidéo** : hf_mult_replace_object_flash (Genjutsu), dans 3 projets (IT).
- **Images** :
  - nano_banana_flash par défaut ;
  - nano_banana_pro pour les éditions difficiles (corps, produit en main, composite) ;
  - nano_banana_3 dans 1 projet ;
  - essais isolés de cinematic_studio_2_5, seedream_v5_lite et gpt_image_2_6 (COLONEL).
- **Taux de reprise [D]** :
  - b-roll muet ≈ 1,5–2,5 prises par plan ;
  - réplique Gemini ≈ 4–7 prises (GARDE-DE-LUCAS ≈ 6) ;
  - OOH Seedance = 2 prises parallèles, sans relance.

## (a) Défauts les plus fréquents, du plus au moins fréquent, avec le correctif qui a marché

1. **Texte ou étiquette qui se déforme, texte parasite** (11/14 projets) [D].
   - Correctifs :
     - « labels never change or morph » ;
     - « Texts never change, never morph, never scroll, letters are never replaced by other letters » ;
     - « No subtitles, no on-screen text, no captions » ;
     - « no readable words anywhere » ;
     - remplacer les enseignes par « a plain dark sign with no letters at all » ;
     - flacon non officiel → « brand name smudged and unreadable ».
   - Chiffres verrouillés explicitement : « It is always "3 plantes", never "4" ».
   - Faute dans une langue cible corrigée à la main : « DRENANTE, not DRAINANTE ».
2. **Accent québécois ou canadien sur les voix FR** (7/9 projets Gemini) [O].
   - L'escalade qui a fonctionné : bloc VOICE en fin de prompt « Everyday spoken French from France, standard metropolitan Parisian accent, absolutely not Québécois, not Canadian French ».
   - En dernier recours (BUSTES) : bloc voix rédigé **en français**, « comme un animateur de radio parisien. Aucun accent québécois, aucun accent canadien, aucun accent du Sud ».
   - Italien : « Everyday spoken Italian… no regional accent ».
3. **Réplique répétée, mots ajoutés, fin coupée ou hors délai** (8/9 projets Gemini) [D].
   - Correctifs :
     - « exactly once, with no repeated words, finished before the Nth second » ;
     - puis « each word said only one time, nothing repeated, nothing added after the last word » ;
     - « Say the sentence one single time and stop right after the last word « … ». Never repeat any part of it » ;
     - « pronouncing every word clearly including the last one ».
   - Lignes de plus de ~8–9 s : tronquées, il faut les découper en répliques de 2,5–7 s (FOUNDER). Exception : 13 s accepté pour l'enfant (LUCAS).
   - Démarrage tardif : « She starts speaking in the first half second ».
4. **Personnages qui ne doivent pas parler mais bougent les lèvres, voix en trop** (6 projets) [D].
   - Correctifs :
     - « The father does not speak, mouth stays closed » ;
     - « his lips stay sealed the whole clip » ;
     - « Only this line is spoken, by this one person / by one voice » ;
     - inserts muets : « Nobody speaks, all mouths stay closed ».
5. **Produit incohérent** (8 projets) [D].
   - Défauts : le flacon tourne, se dédouble, change de main, apparaît de nulle part, est à la mauvaise taille ou a l'air « collé ».
   - Correctifs :
     - « no second bottle appears » ;
     - « The bottle does not rotate… label always faces the camera » ;
     - « The bottle stays in his left hand » ;
     - « Nothing appears out of thin air: every object comes out of the jacket » ;
     - « Real 60 mL size, smaller than his hand » ;
     - intégration : « same grain… shadows of his fingers on the label… including on the bottle ».
   - Solution radicale (COLONEL) : **retirer le flacon de la frame de départ** et le faire sortir de la poche dans le clip.
6. **Objets qui se multiplient ou bougent** (6 projets) [D].
   - Correctifs :
     - « Exactly two/three … » ;
     - « same number of boxes » ;
     - « never vanish, never duplicate » ;
     - « no other mannequin ever appears and they never move » ;
     - « nothing moves on the counter » ;
     - « No new character enters ».
7. **Blocages NSFW** (9/14 projets, ~70 générations perdues) [O].
   - Déclencheurs observés :
     - ventre ou bourrelets nus pétris (« fat rolls… squash and jiggle ») ;
     - pipette « under her tongue » avec « dark liquid » ;
     - mannequin médical torse nu ;
     - scène avec **enfant** (« she swallows », « hands on his lap », enfant sans plateau) ;
     - CTA « perdre votre offre » trop long.
   - Correctifs :
     - « silicone display mannequin… kneads… like dough » ;
     - « small herbal dropper pipette… herbal extract » ;
     - « friendly herbal wellness consultation » ;
     - « wearing a simple grey fitted t-shirt… no outline of any organ » ;
     - « A calm professional courtroom scene from a family film » ;
     - raccourcir la réplique.
   - Une part reste aléatoire : le même prompt peut être bloqué puis passer à la relance.
8. **Plan figé, mouvement trop lent, fin morte** (7 projets) [D].
   - Correctifs :
     - « Constant movement from the first to the last frame, never still » ;
     - « Subtle natural camera movement, constant small motion, never frozen » ;
     - « Energetic fast push-in from the first frame » ;
     - « everything happens within the first two seconds » ;
     - fin de clip : « keeps the same gaze and place until the last frame, breathing, eyes alive; no new gesture ».
9. **Corps et âge qui dérivent** (6 projets) [D].
   - Correctifs :
     - « never pregnant-looking, never obese » ;
     - « clearly not pregnant » ;
     - « her face never becomes younger » ;
     - « flat and soft, no abs » ;
     - « Exactly two arms, two hands… five fingers each » ;
     - bascule flash → pro pour obtenir un ventre plus marqué.
10. **Prononciation** (4 projets) [O].
    - Correctifs :
      - « Lynaé is pronounced "li-na-É" » ;
      - « Hashimoto pronounced a-chi-mo-to » ;
      - « THE… prononcé à l'anglaise ». L'écriture phonétique « zeu » a été abandonnée.
11. **Accessoire ou trait de perso qui fuit dans d'autres scènes** [D].
    - Correctif : « She has no chewing gum: no bubble ever appears, nothing in her mouth ».
12. **Regard caméra non voulu**, ou l'inverse.
    - Correctifs : « never looks at the camera » / « He looks straight into the lens the whole time ».
13. **Cadrage OOH et éléments de preuve** [D].
    - Défauts : panneau trop petit, caméra du mauvais côté, téléphone visible, horloge fausse ou illisible.
    - Correctifs :
      - cadrage en pourcentages (« fills about 60 percent of the frame height and 65 percent of the frame width ») ;
      - « Nobody holds a phone in the frame » ;
      - édition ciblée de l'horloge « reads "23:12" in large green digits ».

## (b) Formulations gagnantes à réutiliser telles quelles

**Plan parlé (Gemini Omni Flash)**, dans cet ordre :
```
Use the image as the opening frame. In a single continuous shot, no scene cuts. [Style]; keep the characters, outfits and setting exactly as the image.
LOOK: Real phone footage filmed by an ordinary person, phone on a tripod, natural skin texture, no filter; everything stays entirely natural.   (réaliste)
<NOM> VOICE: <NOM> sounds like an ordinary <âge en lettres>-year-old French <femme/homme>, not an actor and not a voice-over: <timbre, débit, souffle>. Recorded live in the room with natural room acoustics. Everyday spoken French from France, standard metropolitan Parisian accent, absolutely not Québécois, not Canadian French.
SHOT/ACTION: <geste>. Subtle natural camera movement, constant small motion, never frozen. <Autre perso> does not speak, mouth stays closed. <NOM> keeps his eyes on <X> the whole time and never looks at the camera.
LINE: <NOM> says, exactly once, with no repeated words, pronouncing every word clearly including the last one, finished before second <N>: « … » After the line <NOM> keeps the same gaze and place until the last frame, breathing, eyes alive; no new gesture.
The brand name Lynaé is pronounced "li-na-É". Say the sentence one single time and stop right after the last word « … ». Never repeat any part of it.
AUDIO: Only this line is spoken, by one voice. <room tone précis>. No music. No subtitles, no on-screen text, no captions.
```
**Insert muet (Kling / Happy Wan / Magi)** :
« [Style]. Keep the drawing, characters, outfits, setting and framing exactly as the start image. Action: … Constant natural movement from the first to the last frame, never still; one slow camera move. Nobody speaks, all mouths stay closed. No new character enters. [labels never change or morph]. Silent. No subtitles, no added text. »
Variantes :
- plan top-down de mains : « Top-down static camera locked above…, … never move and never change; text never morphs. Only the … real hand moves, naturally and continuously, with its real shadow on the page » ;
- écriture ou dessin : « the ink appearing exactly where the tip passes » ;
- Magi : « Sound: …; no music, no speech ».

**Fiche perso** :
« Image 1 is a STYLE reference only (…). Draw a completely different woman, not anyone in image 1. Subject / Face / Eyes / Eyebrows / Skin / Silhouette (exactly two arms and two hands) / Wardrobe (no badge, no insignia, no logos) / Lighting / Pose: neutral reference stance, front-facing, hands empty / Camera: 50mm straight on, full body with feet in frame / Background: flat neutral grey studio backdrop. No text. »

**Édition d'image** :
« Edit image 1. Keep image 1 exactly identical: same camera position, same framing, … same lighting. Change only <N> things: … Nothing else changes. Exactly two hands. »

**Remake d'une pub de référence** :
« Edit image 1, a frame from … Keep exactly its framing, camera angle, composition, poses, gestures, lighting… <PERSO> (face, hair and outfit from images 2 and 3)… Replaces <X> of image 1. … Any American element becomes French (no US flag, no American porch houses, no English text, no brand logos). Erase all subtitles and every text overlay. Each person has exactly two arms and two hands. »

**Produit réel** :
- « <<<id>>>… label must stay exactly as on the product » ;
- « Real 60 mL size, smaller than his hand » ;
- « same grain and softness as the rest… his fingers' shadows on it ».

**OOH Seedance (20 s)** :
- caméra : « Real vertical iPhone video filmed handheld at night… no stabilisation, no colour grading. One single continuous take, no cuts » ;
- « Exposure is set on the screen: no blown-out white, every letter stays sharp and readable » ;
- « THE SCREEN CONTENT is exactly the poster reference image… Its texts are exactly: "…" » ;
- « Texts never change, never morph, never scroll, letters are never replaced by other letters. It is always "3 plantes", never "4" » ;
- timeline « 0-4 s / 4-8 s / 8-11 s / 11-14 s / 14-20 s » avec événements au dixième ;
- « Sound: … No voice, no speech, no music » ;
- frame de départ avec l'écran **vide** (« plain blank, glowing bright cream-white »).

**Traduction dans la vidéo (replace-object)** :
« The video has two shots. First shot: replace the sign … by the sign of image 1 reading "…", same place, size, perspective, light and camera tracking. … Keep the cut between the two shots, the characters, faces, movements … exactly as in the source video. No other text. »

## (c) Ce qui a provoqué les changements de moteur
- **Wan 2.7 / Wan 3.0 (lip-sync sur audio) → Gemini** (FOUNDER) [O]. Test A/B sur les mêmes répliques, puis les répliques finales ont été refaites en Gemini. [D] Le rendu ou la synchro Wan a été jugé moins bon ; la voix native Gemini a été gardée.
- **Kling → Happy Wan pour les inserts muets** (projets du 14/12) [O]. [D] C'est une évolution de process (moins cher, cohérent avec le skill oneshot actuel) plutôt qu'une réaction à un défaut précis.
- **Kling/Gemini → Magi 2** pour les styles « figurine clay » et « village 3D » [O]. [D] Il fallait des sons d'ambiance natifs et une meilleure fidélité au style cartoon.
- **Assemblage de plans → Seedance 2.5** pour les plans-séquences de 20 s avec texte animé lisible (3 projets OOH) [O].
- **nano_banana_flash → nano_banana_pro** [O] : ventre plus marqué (NATURO), composite produit en main (COLONEL), édition qui doit garder l'image identique. [D] Flash ignorait les déformations demandées ou dégradait le reste de l'image.
- **Test multi-moteur sur un plan produit** (COLONEL : cinematic_studio, seedream, gpt_image, pro) [O]. [D] Aucun ne donnait un flacon bien intégré ; la solution a été de changer la mise en scène, pas le moteur.
- **Gemini FR → Gemini IT** (regénération complète des répliques) et **replace-object** pour le texte dans les plans muets, au lieu de doubler la voix [O].

## (d) Ce que l'IA autonome doit vérifier elle-même

**Sur chaque image (avant de la passer à la vidéo)** :
1. Nombre de personnes, de bras, de mains (5 doigts) et d'objets = exactement ce qui est demandé (« Exactly N »).
2. Aucun texte lisible non voulu : enseigne, poster, sous-titre, logo de marque tierce, élément « américain ».
3. Texte voulu exact au caractère près : étiquette « COMPLEXE DRAINANT », chiffres (3 plantes, -40 %, 23:12), langue cible sans faute (DRENANTE).
4. Flacon : bonne taille (60 mL, plus petit qu'une main), étiquette face caméra, un seul flacon, même grain et ombres que la scène (pas l'air « collé »).
5. Corps et âge : âge conforme, pas d'air enceinte ni obèse si non voulu, pas d'abdos, visage pas rajeuni.
6. Bouche fermée sur les frames de départ des plans parlés ; regard dans la bonne direction.
7. Cadrage : sujet ou écran à la proportion demandée ; pas de téléphone ni de main parasite visible.
8. Cohérence du perso avec sa fiche : tenue, coiffure, accessoires, et pas d'accessoire d'une autre scène (chewing-gum).

**Sur chaque clip** (frames extraites à 0 / 25 / 50 / 75 / 100 % + transcription audio) :
1. **Transcription = réplique exacte**, dite une seule fois, sans mot ajouté ni répété, dernier mot complet, terminée avant la durée cible ; démarrage dans la 1re demi-seconde.
2. **Accent** : pas de québécois ni de canadien. Si le doute persiste après 2 relances, passer au bloc voix rédigé en français.
3. **Un seul locuteur** ; les autres ont la bouche fermée ; pas de voix off ajoutée, pas de musique.
4. **Prononciation** de Lynaé (« li-na-É ») et des noms propres.
5. **Pas de plan de coupe**, pas de nouveau personnage, pas d'objet apparu de nulle part ou dédoublé.
6. **Étiquettes et textes identiques** de la 1re à la dernière frame : comparer l'OCR des frames extraites.
7. **Mouvement présent tout du long** (pas de freeze) ; fin de clip vivante sans geste parasite.
8. **Produit** : ne tourne pas, ne change pas de main, ne change pas de taille.
9. **Statut NSFW** : reformuler selon la table (a)7 et relancer une fois tel quel, car une part est aléatoire.

**Règles de relance dérivées** :
- Max ≈ 3 relances par plan muet, ≈ 6 par réplique.
- Au-delà : découper la réplique, changer la mise en scène (ex. sortir le produit de la frame) ou passer flash → pro, plutôt que de relancer à l'identique.
