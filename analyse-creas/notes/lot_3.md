# Lot 3 — Analyse des créas Higgsfield (Lynae)

Méthode : lecture seule (get_project, list_project_assets, get_project_asset_summary, get_project_asset_prompt). Aucune génération ni modification.
Les prompts ont été échantillonnés : toutes les vagues de vidéos sont repérées par horodatage et environ 10 à 20 prompts sont lus par projet. Les images sont lues par échantillon.
Légende : **[O]** = observé dans les données (prompt, statut, compte) ; **[D]** = déduit (le défaut est inféré de la correction ajoutée entre deux versions).
Limite outil : `list_project_assets` renvoie environ 16 items par page même avec size=50. Les comptes viennent donc de `get_project_asset_summary`. Aucune review ni aucun like dans tout le lot : impossible de savoir quelle prise a été gardée [O].

---

## 1. C-BIDE-RESERVOIR-13J-MAGI2 (0ecfb42b)
- **Volumes [O]** : 90 assets, dont 41 vidéos magi_2 (1 nsfw) et environ 49 images nano_banana_flash (1 nsfw). Produit le 30/11 entre 10:34 et 10:55 (environ 20 min).
- **Type** : cartoon 2D rétro années 50 (« educational advertising film », grain pellicule). Un homme dont le ventre est un réservoir à hublots. Plans muets avec SFX ; la voix off est ajoutée au montage [D].
- **Bloc vidéo [O]** : « Retro 2D vintage cartoon animation, 1950s American educational advertising film look with film grain. Keep the drawing, the character and the framing exactly as the start image. Static camera, constant movement from the first to the last frame, never still. Action: … Sound: … No speech, no voice, no music. No text. »
- **v1 → v2** : ajout de « never still » [O], car les clips étaient figés [D].
- **Corrections [O] → défaut [D]** :
  - « No worms, no creatures, nothing alive inside » → bestioles parasites dans le réservoir.
  - « Exactly two arms, two hands » → membres en trop.
  - « His belly stays flat and the same size from the first to the last frame; his body shape never changes » → le ventre regonflait en fin de clip.
  - « The newspaper does not rotate: its headline text and printed picture never change » et « the small shelf tag text never changes » → texte qui morphe.
  - « The bottle keeps exactly the same shape, size and label; the label text never changes, never morphs, and stays facing the camera » + « Very slow push-in ».
- **NSFW [O]** : « soft sagging chest » a été bloqué en image et en vidéo. La correction a été « his shirt stays fully buttoned ».
- **Packshot [O]** : « Label fully legible, facing camera, nothing changed on the label. Soft contact shadow under it. Nothing else in the image. »
- **Références [O]** : le flacon passe par l'élément `<<<55e5d7da-…>>>`. Le personnage est généré avec « same style as image 1, same face, hair and clothes as image 2 ».

## 2. C-LA-CLIO (228bd8c0)
- **Volumes [O]** : 391 assets, dont 141 vidéos toutes magi_2 et environ 250 images nano_banana_flash. Images le 04/12, vidéos le 05/12 entre 02:20 et 03:25.
- **Type** : drama 3D familial (« Stylized 3D animated feature film, family drama »). Personnages HERO, YAS, GIRL et PATRON. Clips muets ; dialogues et voix off au montage [D].
- **Bloc [O]** : « Keep the characters, faces, hair, clothes, setting, framing and 3D render exactly as the start image. One single continuous shot, no cuts. Constant natural movement from the first to the last frame, never frozen: breathing, blinking, small gestures. No extra people ever enter the frame. … Silent. No subtitles, no captions, no added text, the image never shows words. »
- **Cadence [O]** : lots de 12 à 16 clips en parallèle, souvent 2 prises identiques du même prompt.
- **Coup de poing, au moins 6 versions [O]** :
  1. « Within the first second »
  2. « Within the first half second YAS's fist lands hard on HERO's jaw: clear impact »
  3. « Slow motion … slight shake on the impact »
  4. « In the first second YAS shoves HERO back, then immediately punches »

  Défaut [D] : le coup arrive trop tard ou sans contact visible.
- **Gifle [O]** : « clear visible impact, her head snaps to the side ».
- **Voitures [O] → défaut [D]** :
  - « the black car behind him keeps its full closed roof » → toit qui disparaît.
  - « The dark car … stays completely dark and empty for the whole shot: interior light off, nobody inside » → personnage fantôme dans la voiture.
  - « the car and the bags never move », « she never gets out ».
  - « No blood » est systématique.
- **Images [O]** :
  - Décors recyclés d'une autre prod : « Edit image 1 … Turn this barber shop into a small French neighbourhood tabac-PMU bar ».
  - Fille générée comme « daughter of the woman in image 1 and the man in image 2 ».
  - Continuité de blessure : « Keep his stitches above the left eyebrow » → « only a small healed scar ».
  - Autres lignes : « Exactly two arms and two hands per person », « Everything looks French », « No readable words anywhere, no brand logos ».

## 3. C-RACAILLE-TINDER-COLONEL (3e4fb525)
- **Volumes [O]** : 79 assets, dont 37 vidéos toutes happy_wan (16/12, 07:52 à 08:46) et environ 42 images (non lues en détail). Pas d'audio.
- **Type** : drama 3D comique : mari trompé via une appli, transformation au contact d'un colonel de la Légion, flacon.
- **Format multi-plans timecodé [O]** : « REFERENCES: Image 1 is … Image 3 is the hero's face sheet … The sheets are references only: never show a sheet, grid, split panels or a grey studio background. Keep every face, body, hair and outfit exactly as in the sheets … STYLE: stylized 3D animated feature film, cinematic, vertical 9:16, hard cuts exactly at the timecodes … Silent: no music, no text, no subtitles, no logos. SHOTS: 0.0-2.6s: … »
- Chaque clip dure 11 à 20 s et contient 3 à 6 plans. Les références combinent une image en pied et une face sheet séparée [O].
- **Corrections [O] → défaut [D]** :
  - « all characters are white French men » → « all main characters are white French people except Yassine who keeps his exact face » → la consigne globale blanchissait Yassine.
  - « In the gym there are only ordinary civilian gym members …: no soldiers, no kepis, no camouflage in the gym » → les références du flashback contaminaient la salle de sport.
  - Flacon secoué : « label turned away », pour éviter que l'étiquette morphe.
  - « keep its shape, size (fits in a hand) » → flacon trop gros.
- **Inserts téléphone [O]** :
  - « The phone stays seen from the front, screen facing the camera the whole time … never change, never morph, no scrolling ».
  - « taps the blue button right away » → action trop tardive [D].
  - « the red bow stays stuck on its back » → accessoire perdu [D].
- **Modération préventive [O]** : « tasteful, no nudity », « underwear stays on ».

## 4. C-LA-CHAMBRE-DE-JADE (4eb6dd6a) — projet le plus riche
- **Volumes [O]** : 712 assets. 243 vidéos, dont 140 gemini_omni_flash_1_2 (plans parlés FR, voix générée dans la vidéo) et 103 kling3_0 (plans muets). 455 images nano_banana_flash. 6 nsfw. Tout le 07/12.
- **Type** : drama 3D familial dialogué (père, fille de 9 ans, mère, beau-père muscu, ami Bastien).
- **Options de personnages [O]** : plusieurs descriptions *différentes* par personnage (Jade v1 « round face, light freckles, hazel eyes, low pigtails » contre v2 « oval, a lot of freckles, green eyes, high bouncy pigtails »).
- **Fiche [O]** : « Image 1 is ONLY a rendering-style reference …; do not copy the man. Pose: neutral reference stance, front-facing, hands empty … 50mm straight on, full body with feet in frame … flat neutral grey studio backdrop. »
- **Costumes [O]** : « Only change her clothes » + « covers the chest completely ».
- **Bloc Kling muet [O]** : « … keep the characters, outfits, setting and light exactly as the start image. Constant natural movement … never still; one slow camera move. ACTION: … Nobody speaks, all mouths stay closed. Only quiet natural room tone. No music, no voice. »
  - Ajout en fin de prod : « His mouth stays closed, he does not speak » [O]. Kling animait les lèvres [D].
- **Bloc Gemini v1 [O]** : « Use the image as the opening frame. In a single continuous shot, no scene cuts. X VOICE: … not an actor and not a voice-over … standard metropolitan Parisian accent, absolutely not Québécois. SHOT: … LINE: X says, exactly once, with no repeated words, finished before second 6: « … » AUDIO: Only this line is spoken, by one voice. No music. No subtitles. »
- **Ajouts v2 [O] → défaut [D]** :
  - « not Canadian French » → accent québécois.
  - « Recorded live in the room with natural room acoustics » → voix de studio.
  - « ACTING: … never exaggerated, like a real person » → surjeu.
  - « pronouncing every word clearly including the last one » → dernier mot mangé.
  - « Every word is said, in this order, nothing skipped » → mots sautés.
  - « only a short breath, less than half a second, between the sentences » → silences trop longs.
  - « no false start, no stutter, no repeated syllable » → bégaiement.
  - « After the line X keeps the same gaze and place until the last frame … no new gesture » → gestes improvisés après la réplique.
  - « looks slightly off-camera at someone, never into the lens » → regard caméra.
  - « CAST: On the LEFT … On the RIGHT … his lips stay sealed … only the bald man with glasses talks » → mauvais personnage qui parle.
  - « not a voice actress and not an adult imitating a child » → fausse voix d'enfant.
- **NSFW [O]** : sur Kling, une fillette endormie sur un canapé la nuit.
- **Retakes [O]** : 2 à 3 prises identiques par réplique, en 5 vagues (09:28 → 11:35). Cela fait environ 4 à 5 générations par réplique [D].

## 5. C-22-JOURS-HASHIMOTO (5cc222d3)
- **Volumes [O]** : 138 assets, dont 63 vidéos magi_2 et environ 75 images (nano_banana_flash, plus gpt_image_2_6 pour le flacon). Produit le 08/12.
- **Type** : film 3D fantasy (reine-momie, thyroïde, transformation par étapes). Adaptation d'une prod existante [O] : « Erase the small white subtitle text and remove the queen character ».
- **gpt_image_2_6 [O]** pour remplacer le flacon avec une étiquette lisible : « label facing the camera and fully readable … Same place and same size as the old bottle, smaller than the jars ».
- **Bloc Magi [O]** : « Keep the character, render, framing and lighting exactly as the start image. One single continuous shot, no cuts. Fast action from the very first frame. … Nobody speaks or sings: mouth stays closed and jaw never moves. No text, no subtitles. »
- **Ceinture-corde, au moins 4 versions [O] → défaut [D]** :
  - « The belly widens sideways, never forward into a round ball » et « never looks pregnant » → ventre de femme enceinte.
  - « linen dress always stays on … never bare skin » → risque de nudité ou de modération.
  - « Within the first second » → action trop lente.
  - « Her hands stay at her sides ».
- **Autres [O]** :
  - « Her eyes never glow » → effet fantasy parasite [D].
  - « The pill box stays plain white with no writing ».
  - « its text stays perfectly still and readable ».

## 6. C-ON-VOUS-A-MENTI-SQUELETTE (72c9279a)
- **Volumes [O]** : 142 assets, dont 56 vidéos : 29 seedance_2_5 (plans chantés) et environ 27 magi_2 (b-roll muet). Environ 86 images. Produit le 06/12 entre 06:22 et 07:05. La chanson est fournie en référence audio (pas d'audio généré dans le projet).
- **Type** : clip musical FR : squelette cartoon à ventre d'eau bleue, foule de femmes de 50 à 65 ans, Noël.
- **Bloc Seedance [O]** : « Clean bright 3D animated film. Use the image as the first frame; keep … and the framing exactly. One single continuous shot, no cuts. He sings the audio reference to the camera in French, jaw and teeth in perfect lip sync with every sung syllable. Action: … Camera: slow push-in. Constant movement until the last frame. No subtitles, no text. »
- La v1 citait les paroles ; les versions suivantes ne les citent plus [O]. L'audio de référence suffit [D].
- **Bloc Magi [O]** : « … Keep … exactly as in the start image. [action]. Slow push-in. Constant movement until the last frame. Silent. No text. »
- **Garde-fous [O]** :
  - « Exactly two feet » et « Both feet on the floor » → lévitation [D].
  - « All labels face the camera and never change ».
  - « nobody enters the circle » → figurants envahissants [D].
- **Cadence [O]** : 13 clips Seedance lancés d'un coup ; le plan final a été refait seul à 07:05.

## 7. C-EMPLOYE-ENTREPOT (902226f4)
- **Volumes [O]** : 101 assets, dont 50 vidéos gemini_omni (au moins 1 nsfw). Images nano_banana_flash, plus nano_banana_pro lancé avec le même prompt (A/B). Produit le 06/12.
- **Type** : UGC réaliste. Magasinier de 55 ans en entrepôt Lynae, selfie face caméra et POV mains gantées.
- **Fiche réaliste [O]** : « Candid smartphone photo, natural flat daylight, natural skin texture with pores and fine lines, no filter, no retouching … Exactly two arms, two hands. »
- **Bloc Gemini UGC [O]** :
  - « LOOK: Real selfie phone footage filmed at arm's length …, handheld with a slight natural shake, wide-angle, natural skin texture, no filter »
  - Variante POV : « Real first-person POV phone footage … His face is never seen »
  - « VOICE: The voice of the man filming, just behind the camera … Recorded live with the phone microphone in a huge warehouse, natural hangar echo »
- **NSFW [O]** sur « plaintes de clientes qui se sont fait arnaquer » et « counterfeit websites ». La réplique a été découpée et le fragment « qui se sont fait arnaquer. » régénéré seul [O].
- **Prononciation [O]** :
  - « (the last word is pronounced li-na-é) »
  - « Flow is pronounced the English way »
  - « including the word "vous" right after "d'accord avec" » → mot avalé [D].
- **Objets [O]** :
  - « The pallet is a solid object: it never vanishes, never fades, never shrinks ».
  - « The pages never turn white … booklet never changes design ».
  - « The water stays clear … never fills with colour ».
  - « Every box keeps exactly the logo … the word Lynae, no accent, no other letters ».
- **Packaging [O]** : « a bottle fits in a closed hand ». La cale carton a été refaite plusieurs fois (« bottles are half below the surface of the insert ») ; les flacons flottaient sur la cale [D].

## 8. C-HOMME-DE-PIERRE (a27d9878)
- **Volumes [O]** : 137 assets. 71 vidéos : 68 magi_2 (dont 1 « failed ») et 3 kling3_0 en toute fin. Environ 66 images. Produit le 01/12 entre 13:15 et 13:34.
- **Type** : film 3D fantasy. Ouvrier en statue de pierre fissurée, fatigué ; des « golden cracks » apparaissent après le produit. Muet, voix off au montage [D].
- **Bloc [O]** : « Keep the character, clothes and framing exactly as the start image. One single continuous shot, no cuts. Constant movement from the first to the last frame, never still. Camera: … Action: … No subtitles, no added text. »
- **Changement de moteur [O]** : les plans « cable coil » et « profile dolly » ont été faits en magi_2 à 13:28, puis refaits en kling3_0 à 13:33. Le Keep ajoute « yellow hard hat » et le prompt ajoute « Silent. ».
  - Défaut [D] : Magi perdait le casque et/ou ajoutait du son.
- **Corrections [O]** :
  - « His eyes never glow, no light in his eyes, no glowing cracks on the boy » → l'effet du père contaminait l'enfant [D].
  - « the labels never change, never morph, the bottles never move ».
  - « slowly turn the bottle a few degrees toward the camera ».
  - « they still do not meet » → le modèle « réussit » l'action censée rater (le gilet qui ferme) [D].

## 9. C-DEUX-VERRES-HOMME (af7745b7)
- **Volumes [O]** : 67 assets, dont 44 vidéos gemini_omni et environ 23 images. Produit le 30/11 entre 06:57 et 07:25.
- **Type** : UGC « test des deux verres ». L'homme répond Oui ou Non et met une goutte dans le verre de gauche ou de droite ; plans d'écoute muets ; réplique promo.
- **Garde-fous objets [O]** : « The two clear glasses never move and never change. The small amber bottle stays standing between the glasses, label facing the camera, sharp and unchanged. Exactly two arms, one single dropper, one single bottle. »
- **Retakes du « Non » (v1 06:57 → v2 07:24) [O] → défaut [D]** :
  - « black rubber bulb on top, thin glass tube pointing straight down » ; « exactly ONE single drop … forms at the lower tip … never from the bulb » → la goutte sortait du mauvais endroit.
  - « never travels, never goes near the left glass » → la pipette changeait de verre.
  - « the water stays almost clear … never changes colour ».
- **Plan d'écoute [O]** : « complete silence of voices: no words, no speech, no humming, nobody talks on or off camera ». Gemini inventait des sons [D].
- **Prononciation [O]** : « PRONUNCIATION: the brand name Lynaé has three syllables, li - na - É … exactly like the end of « café » … never « li-na-i », never « lin ». »

## 10. C-SAGE-OUI-OU-NON (b80a8331)
- **Volumes [O]** : 93 assets. 82 vidéos toutes gemini_omni_flash_1_2. 9 images, nano_banana_flash et gpt_image_2_6 avec le *même prompt* (A/B). 2 musiques elevenlabs_music_v2_5. Produit le 08/12 entre 00:52 et 01:42 (environ 50 min).
- **Type** : UGC réaliste. Grand-père chinois de 80 ans dans une cour de temple, test Oui/Non (tasse jaune à gauche = Oui, tasse rose à droite = Non) avec pipette, plus des répliques conseils.
- **Images [O]** :
  - Adaptation d'une photo existante : « Edit image 1, a real smartphone photo … Image 2 is a close-up of his face: keep this exact face … Erase every caption, red label and subtitle ».
  - Éléments `<<<flacon>>>` et `<<<boîte 351c7bde>>>`.
  - Correction : « Change only the bottle: it is much too big. Make the bottle its real size … a small 60 mL dropper bottle, shorter than his hand ».
- **Voix [O]** : « low and slightly husky » (00:56) → « medium-pitched old man's voice, a little thin …, never deep, never booming » (01:01+). La voix était trop grave ou faisait doublage [D].
- **Plans Oui/Non, v1 (01:01) → v2 (01:23)** :
  - Caméra [O] : « Fixed frontal camera, slight natural handheld shake » → « locked-off camera on a tripod …: absolutely no zoom, no push-in, no camera movement at all. The framing of the table and of both cups stays exactly identical from the first to the last frame ». Défaut [D] : la caméra dérivait et les raccords entre plans Oui/Non étaient impossibles.
  - Goutte [O] : « until the tip of the dropper is directly above the center of the YELLOW cup, just above its rim … a single tiny golden drop falls straight down ». Défaut [D] : la goutte tombait à côté.
  - Tasses [O] : « The cups stay empty and white inside, they never fill, never change shape, size, color or position ».
  - Plan Non [O] : « his left hand leaves the table and rests on his lap, out of the way, and he leans forward and stretches his right arm across the table ». Défaut [D] : le bras croisait mal.
- **Timing [O]** : « From the start until 2.3 seconds he stays completely silent and listens to a woman off-screen … he says nothing before 2.3 seconds ». Cela laisse la place à la question en voix off.
- **Options de jeu en parallèle [O]** : clin d'œil + toast, rire franc, haussement d'épaules, mains jointes, moue.
- **Dernière réplique (01:41) [O]** : « His right hand grips the bottle firmly from the first to the last frame and never lets go; the bottle never leaves his hand, never floats ». Le flacon flottait [D].
- **Musique [O]** : « Very soft, minimal background music … made to sit far behind spoken voices … No drums … no vocals … constant low intensity … loopable ».
- **Taux de retake** : environ 82 clips pour 8 à 10 répliques, soit environ 8 générations par réplique [D]. Le plan à objet précis (goutte, tasse) coûte cher.

## 11. C-3-MYTHES-PODCAST (d71e1ada)
- **0 asset [O]** : projet vide, rien à analyser.

## 12. LYNAE-HOMME-SI-VOUS-LYMPHE (e5b0b618)
- **Volumes [O]** : 72 assets, dont 30 vidéos toutes kling3_0 et 42 images nano_banana_flash. Produit le 09/12. Environ 28 vidéos en une seule vague (09:20–09:21), puis 2 retakes (09:23 et 09:44). Pas d'audio dans le projet ; la voix off est faite ailleurs [D].
- **Type** : voix off + environ 28 b-rolls muets. Le style mélange plusieurs registres :
  - réaliste handheld (homme de 55 ans au ventre gonflé, chevilles marquées) ;
  - « 3D medical CGI » (lymphe, cœur, reins) ;
  - infographie 3D ;
  - croquis graphite ;
  - macro de plantes.
- **Bloc Kling court, réutilisé à l'identique [O]** : « Keep the image, characters and framing exactly as the start image. Constant movement from the first to the last frame, never still. [Realistic handheld phone footage | 3D medical CGI | Macro footage]. <1 action>. <slow push-in / slow orbit / slow tilt>. Silent. No subtitles, no added text. »
- **Taux de retake très bas [O]** : 2 sur 28. Un b-roll muet simple avec une seule action passe en 1 prise.
- **Retakes [O] → défaut [D]** :
  - Cheville : « His fingers finish pulling the sock down » → nouvelle image « no sock at all » + « thumb presses into the swollen skin … leaving a small dent … Bare foot, no sock ever appears ». La chaussette réapparaissait ; il vaut mieux une action sans objet qui disparaît.
  - Infographie : « Locked-off static camera, the frame never moves … only the red line animates … The bottom axis and its four labels stay perfectly still and identical to the start image ». Les labels morphaient.
- **Images [O] → défaut [D]** :
  - « Only fix his feet: both feet wear the same pair of low running sneakers … both shoes complete and identical ».
  - Boîte : la référence `<<<351c7bde>>>` seule → face décrite mot pour mot : « teal background, beige Lynae logo, COMPLEXE DRAINANT in large white letters, COMPLEXE DE 3 EXTRAITS VÉGÉTAUX underneath, nothing else on the front; the narrow side … is image 2 ». La face de la boîte était inventée.

## 13. C-BIERE-OU-SAUCISSON (eeb41b0f)
- **Volumes [O]** : 2 vidéos lancées à la même seconde le 30/11 à 04:55. Projet satellite ou test [D].
- **wan2_7 [O]** : un personnage gaillet parle sur un audio fourni : « speaks the audio line with friendly upbeat cartoon lip sync … the box and bottle labels never change and never move ».
- **kling3_0 [O]** : bière et saucisson muets : « Both keep their mouths closed the whole time, they never talk. Silent. ».
- Style « Retro 2D hand-drawn cartoon animation ».
- **Routage [O]** : parole sur audio → wan2_7 ; plan muet → kling3_0.

## 14. C-BOURDE-NOEL-GAILLET (f8f277c2)
- **Volumes [O]** : 56 assets. 28 vidéos : 23 seedance_2_5 (1 nsfw) et 5 magi_2. 28 images : 3 nano_banana_flash pour le personnage, environ 25 gpt_image_2_6. Produit le 06/12 entre 12:33 et 13:06 (environ 35 min). Voix en audio de référence importée, pas dans le projet [D].
- **Type** : adaptation d'une vidéo existante. Le personnage à tête de citrouille est remplacé par une mascotte gaillet de Noël, dans un bureau, un plateau TV et une boîte cadeau.
- **Personnage [O]** : « Image 1 is the style, body and outfit reference only … Create ONE new character … flat neutral grey studio backdrop … His head is NOT a pumpkin: his head is a compact round bush of cleavers plant … No text, no label. » 3 options avec le même prompt ; une seule est retenue [D].
- **Plans en gpt_image_2_6 [O]** : « Edit image 1, a frame of a stylized 3D animated film. Keep exactly the same framing … Replace the pumpkin-headed character by the little character of image 2 with his exact head (…tous les traits rappelés…) … Remove every subtitle: no other text anywhere. »
  - Tous les plans portent du texte d'écran : « -4 % », « -40 % », « ALERTE ROUGE », mur d'e-mails. C'est ce qui explique le choix de gpt_image [D].
- **Routage [O]** :
  - Plans muets → magi_2, 1 prise : « No speech, no music … The screen text never changes, never morphs, no scrolling. Sound: keyboard typing ».
  - Plans parlés → seedance_2_5 sur audio de référence, 2 à 3 prises.
- **Bloc Seedance [O]** : « Stylized 3D animated film. Keep the drawing, character, … and the framing exactly as the start image. One single continuous shot, no cuts. The little cleavers-plant character speaks the audio reference in French with perfect lip sync, mouth matching every syllable; when the voice stops his mouth closes, <expression>. Action: … Camera: slow push-in. <textes> never morph. Only voice: the audio reference. No music, no subtitles, no added text. »
- **Retakes (13:06) [O] → défaut [D]** :
  - « word for word from the very first word to the last, at exactly the same timing as the audio reference: he starts speaking at the very beginning of the shot … Only voice: the audio reference, unchanged ». Le lip-sync démarrait en retard ou la voix était altérée.
  - NSFW sur le plan « developer … raises one finger in warning » [O]. Retake : « Family-friendly stylized 3D animated comedy for all ages … The colleague … keeps working quietly at his computer » [O].

---

# Synthèse du lot 3

## (a) Défauts les plus fréquents, classés, avec la correction qui a marché
Le classement se fait par nombre de projets touchés, sur 13 projets non vides. La correction citée est la formulation présente dans la *dernière* version [O]. Son efficacité est déduite du fait qu'il n'y a plus de retake ensuite [D].

1. **Texte, étiquette ou écran qui morphe** (11 projets sur 13 : 1, 2, 3, 5, 6, 7, 8, 9, 10, 12, 14).
   - Fix : « the label text never changes, never morphs, and stays facing the camera » ; « The screen text never changes, never morphs, no scrolling » ; « The bottom axis and its labels stay perfectly still and identical to the start image ».
   - Si l'objet bouge (flacon secoué), le fix est « label turned away ».
   - En image : gpt_image_2_6 + texte de l'étiquette écrit mot pour mot.
2. **Objet qui bouge, se duplique, disparaît, flotte, se remplit ou se transforme** (9 projets : 1, 2, 6, 7, 8, 9, 10, 12, 14).
   - Fix : « X never moves and never changes » ; « is a solid object: it never vanishes, never fades, never shrinks » ; « grips … from the first to the last frame and never lets go; never floats » ; « The cups stay empty … never fill » ; « Exactly one single dropper, one single bottle ».
3. **Parole, chant ou son parasite sur un plan censé être muet, ou mauvais personnage qui parle** (8 projets : 1, 4, 5, 8, 9, 13, 14, et 6 en prévention).
   - Fix : « Nobody speaks or sings: mouth stays closed and jaw never moves » ; « complete silence of voices: no words, no speech, no humming, nobody talks on or off camera » ; « CAST: On the LEFT … only the X talks, his lips stay sealed ».
   - Si le défaut persiste : passer sur Kling avec « Silent. ».
4. **Action trop tardive, sans impact ou ratée** (6 projets : 2, 3, 5, 9, 10, 14).
   - Fix : « Within the first half second … clear impact » ; « Fast action from the very first frame » ; « right away ».
   - Timecode explicite : « From the start until 2.3 seconds he stays silent … At 2.3 seconds … ».
   - Position géométrique : « directly above the center of the YELLOW cup, just above its rim ».
5. **Anatomie : membres, pieds ou chaussures** (6 projets : 1, 2, 6, 7, 10, 12).
   - Fix : « Exactly two arms, two hands, five fingers each » ; « Exactly two feet, both feet on the floor » ; « both shoes complete and identical ».
6. **Modération nsfw** (5 projets : 1, 2, 4, 7, 14). Déclencheurs observés :
   - « sagging chest » ;
   - coups de poing ;
   - enfant endormi la nuit ;
   - « arnaquer » / « counterfeit » ;
   - geste de « warning ».

   Fix :
   - « shirt stays fully buttoned », « covers the chest completely », « No blood », « A wholesome family comedy-drama, nothing violent », « Family-friendly … for all ages » ;
   - découper la réplique sensible et régénérer le fragment seul.
7. **Flacon ou boîte à la mauvaise taille ou avec une face inventée** (5 projets : 3, 5, 7, 10, 12).
   - Fix : « at its real size … a small 60 mL dropper bottle, shorter than his hand / fits in a closed hand » ; face de boîte décrite mot pour mot ; « smaller than the jars ».
8. **Voix générée dans la vidéo (Gemini)** (4 projets : 4, 7, 9, 10). Défauts : accent québécois, voix studio ou doublage, trop grave, mots sautés ou bégayés, dernier mot mangé, « Lynaé » mal prononcé.
   - Fix : bloc VOICE complet (voir b) + « PRONUNCIATION … li - na - É … like « café » ».
9. **Clip figé** : prévenu partout par « Constant movement from the first to the last frame, never still/never frozen ». Il apparaît en correction explicite dans le projet 1.
10. **Contamination entre références ou consignes globales** (3 projets : 3, 5, 8). Exemples : ethnie imposée à tous, soldats dans la salle de sport, yeux lumineux sur l'enfant.
    - Fix : exception nommée (« except Yassine who keeps his exact face ») ; périmètre explicite (« Legionnaires only appear in … ») ; « no glowing … on the boy ».
11. **Caméra qui zoome ou dérive et casse les raccords** (2 projets : 10, 12).
    - Fix : « locked-off camera on a tripod: absolutely no zoom, no push-in … framing stays exactly identical ».
12. **Morphologie qui dérive** (ventre enceinte, ventre qui regonfle) (2 projets : 1, 5).
    - Fix : « widens sideways, never forward into a round ball, never looks pregnant » ; « stays flat and the same size from the first to the last frame ».
13. **Jeu après la réplique et regard caméra** (projet 4).
    - Fix : « After the line X keeps the same gaze and place until the last frame, breathing, eyes alive; no new gesture » ; « looks slightly off-camera at someone, never into the lens ».

## (b) Formulations gagnantes à réutiliser telles quelles [O]
- **Ouverture d'un clip image→vidéo** : « Use the image as the opening frame. In a single continuous shot, no scene cuts. » ou « Keep the image, characters and framing exactly as the start image. One single continuous shot, no cuts. »
- **Mouvement** : « Constant movement from the first to the last frame, never still. » ; « Constant natural movement …, never frozen: breathing, blinking, small gestures. » ; « one slow camera move » / « Slow push-in. »
- **Plan muet** : « Nobody speaks or sings: mouth stays closed and jaw never moves. Silent. No subtitles, no added text. » ; « No extra people ever enter the frame. »
- **Bloc VOICE Gemini** : « X sounds like an ordinary <âge> French <rôle>, not an actor and not a voice-over: … Everyday spoken French from France, standard metropolitan Parisian accent, absolutely not Québécois, not Canadian French. Recorded live in the room with natural room acoustics. » Pour le réaliste : « Recorded live with the phone microphone … »
- **Réplique Gemini** : « LINE: X says, exactly once, with no repeated words, pronouncing every word clearly including the last one, finished before second N: « … » Every word is said, in this order, nothing skipped. Only a short breath, less than half a second, between sentences. No false start, no stutter. AUDIO: Only this line is spoken, by one voice. No music. No subtitles, no on-screen text, no captions. »
- **Après la réplique** : « After the line X keeps the same gaze and place until the last frame, breathing, eyes alive; no new gesture. »
- **Plan à deux personnages** : « CAST: On the LEFT: … On the RIGHT: … Only X talks; Y's lips stay sealed the whole clip. »
- **Lip-sync Seedance** : « lip-syncs the audio reference exactly, word for word from the very first word to the last, at exactly the same timing as the audio reference: he starts speaking at the very beginning of the shot. Mouth matches every syllable; when the voice stops his mouth closes, <expression>. Only voice: the audio reference, unchanged. » Pour le chant : « jaw and teeth in perfect lip sync with every sung syllable ». Ne pas recopier les paroles.
- **Produit** : « The bottle keeps exactly the same shape, size and label; the label text never changes, never morphs, and stays facing the camera. » ; « at its real size: a small 60 mL dropper bottle, shorter than his hand ».
- **Packshot** : « Label fully legible, facing camera, nothing changed on the label. Soft contact shadow under it. Nothing else in the image. »
- **Fiche personnage** : « Image 1 is ONLY a rendering-style reference; do not copy <X>. … neutral reference stance, front-facing, hands empty, arms relaxed. 50mm straight on, full body with feet in frame. Flat neutral grey studio backdrop. No text. » Pour le réaliste : « Candid smartphone photo, natural flat daylight, natural skin texture with pores and fine lines, no filter, no retouching. »
- **Références multi-plans (happy_wan)** : « The sheets are references only: never show a sheet, grid, split panels or a grey studio background. Keep every face, body, hair and outfit exactly as in the sheets. … hard cuts exactly at the timecodes. SHOTS: 0.0-2.6s: … »
- **UGC réaliste** : « LOOK: Real selfie phone footage filmed at arm's length, handheld with a slight natural shake, wide-angle, natural skin texture, no filter. » Pour les plans à raccorder : « locked-off camera on a tripod … no zoom ».
- **Écrans et téléphones** : « The phone stays seen from the front, screen facing the camera the whole time … never change, never morph, no scrolling. »
- **Édition d'image** : « Edit image 1. Keep … exactly as they are. Change only … Nothing else changes. » Pour l'adaptation : « Erase every caption, red label and subtitle: no text anywhere except the bottle label. »
- **Musique de fond (elevenlabs_music)** : « Very soft, minimal background music … made to sit far behind spoken voices. No drums, no vocals, no build-up, constant low intensity, loopable. »

## (c) Ce qui a déclenché un changement de moteur
- **Magi 2 → Kling 3.0** (projet 8, observé) : un même plan est refait 5 minutes plus tard en Kling, avec un accessoire ajouté au Keep (« yellow hard hat ») et « Silent. ». Cause déduite : Magi perd les accessoires et ajoute du son ou de la parole. Kling est aussi le moteur muet par défaut des projets 4, 12 et 13.
- **Parlé, voix générée dans la vidéo → gemini_omni_flash_1_2** (projets 4, 7, 9, 10 : réaliste UGC et drama dialogué). C'est le moteur le plus retaké : environ 4 à 8 générations par réplique.
- **Parlé ou chanté sur un audio existant → seedance_2_5** (projets 6 et 14 : chanson, voix de mascotte importée), ou **wan2_7** (projet 13). Le choix est fait quand la voix doit rester identique d'un plan à l'autre [D].
- **Multi-plans avec plusieurs personnages de référence → happy_wan** (projet 3), avec un prompt à timecodes.
- **Images** :
  - nano_banana_flash par défaut.
  - **gpt_image_2_6 dès qu'il y a du texte lisible** : étiquette flacon (projet 5), écrans « -40 % » / « ALERTE ROUGE » / e-mails (projet 14).
  - A/B nano_banana_flash contre gpt_image_2_6 (projet 10), ou contre nano_banana_pro (projet 7), avec le même prompt : on lance les deux et on garde le meilleur [D].
- **Moteur stable mais prompt retravaillé** : la modération nsfw n'a jamais déclenché de changement de moteur. Elle est contournée par reformulation ou découpage de la réplique [O].

## (d) Ce qu'une IA autonome doit vérifier elle-même
**Sur chaque image (start frame) avant d'animer :**
- Nombre de bras, de mains et de doigts (5), de pieds ; chaussures appariées.
- Le flacon et la boîte sont à la bonne taille : flacon plus petit que la main, plus petit que les pots.
- L'étiquette est lisible, orthographiée exactement (« COMPLEXE DRAINANT », « Lynae » sans accent sur le logo) et face caméra.
- Aucun texte parasite : sous-titres d'une ancienne vidéo, logos, mots dans le décor.
- Le visage, la coiffure et la tenue correspondent à la fiche ; pas de contamination de style ou d'ethnie venue d'une autre référence.
- Rien qui exposera le clip à la modération : poitrine, peau nue, sang, enfant au lit.
- Pour les plans à raccorder (Oui/Non, avant/après) : même cadrage et objets aux mêmes positions.

**Sur chaque clip :**
1. Le clip n'est pas figé ; il bouge jusqu'à la dernière image.
2. L'action demandée arrive dans le délai demandé (premier 0,5 s ou 1 s, ou timecode) et réussit : impact visible, goutte dans la bonne tasse, depuis le bout de la pipette.
3. Aucun texte, étiquette ou écran ne morphe (comparer les images 0, milieu et fin).
4. Aucun objet n'apparaît, ne disparaît, ne se duplique, ne flotte, ne se remplit ou ne change de couleur.
5. Aucun personnage en plus ne rentre dans le champ.
6. Le cadrage ne zoome pas ni ne dérive quand le plan est censé être fixe.
7. Sur un plan muet : aucune voix, aucun chant, aucun murmure ; les lèvres restent fermées.
8. Sur un plan parlé (via transcription) :
   - texte exact, aucun mot sauté ou répété, dernier mot présent ;
   - durée respectée (« finished before second N ») ;
   - accent français de France ;
   - « Lynaé » prononcé « li-na-É » ;
   - c'est le bon personnage qui parle ;
   - pas de silence de plus de 0,5 s ;
   - pas de geste ni de sortie de champ après la réplique.
9. Sur un plan lip-sync (Seedance) : la bouche démarre avec l'audio et se ferme quand l'audio s'arrête ; la voix n'est pas altérée.
10. La morphologie reste stable : le ventre ne regonfle pas et n'a pas l'air enceinte, les yeux ne brillent pas.
11. Pas de statut nsfw ou failed. Si nsfw : reformuler (family-friendly, vêtements couvrants, pas de violence ni de mot « arnaque »), ou découper la réplique.
12. **Règle de relance** (cadence observée, chiffres déduits) :
    - lancer 2 à 3 prises par réplique parlée et 1 prise par b-roll muet simple ;
    - si le même défaut revient 2 fois, ajouter la contrainte négative précise de la liste (a) ;
    - au 3e échec sur un plan muet, changer de moteur (Magi → Kling).
