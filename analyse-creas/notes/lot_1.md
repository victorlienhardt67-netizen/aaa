# Analyse lot 1 — 15 projets Higgsfield (lecture seule)

Méthode : get_project + get_project_asset_summary (comptes) + list_project_assets (vidéos asc/desc, 1re page images) + lecture des prompts (toutes les vidéos tardives = reprises, échantillon des premières, échantillon d'images). NB : list_project_assets renvoie 15 items/page même avec size=50, donc pour les gros projets l'échantillon couvre surtout le début et la fin de la prod (là où se trouvent options persos et reprises). « Observé » = lu dans les prompts/métadonnées ; « Déduit » = interprétation.

## 1. C-LE-COLONEL-LEGION (0b640234) — 09/12/2026
- **Type** : faux micro-trottoir UGC réaliste (journaliste 25 ans + « colonel » ex-Légion 62 ans, rue de village provençal), cible homme (bide d'alcool). Pas de mémoire/brief projet.
- **Chiffres (observé)** : 171 assets = 96 vidéos + 75 images (aucun audio). Aucun review_status / like.
- **Moteurs** : images `nano_banana_flash` ; vidéos parlées `gemini_omni_flash_1_2` (dialogue + voix générés dans le prompt, pas de voix externe) ; b-roll muet / gestes `kling3_0`.
- **Persos (observé)** : 3 options journaliste (24-26 ans, variations cheveux/barbe) + 3 options colonel (61-63 ans, crâne rasé/cheveux ras, cicatrice…), toutes en pied « front-facing, 50mm straight on, feet in frame » sur « flat neutral grey wall ». Décor généré seul (« generous empty space in the centre foreground where two people could stand »), puis composite « Image 1 is the background… from image 3… from image 2 ». Composite généré 2× (même prompt).
- **Voix (observé)** : les 3 premiers clips = même réplique, 3 descriptions de voix différentes (« smoked for years… deep rough low voice » / « former army officer… clipped » / « husky… a little menacing »). La 1re (« smoked for years ») est retenue dans tous les clips suivants → **test de voix A/B/C fait par la vidéo elle-même**.
- **Plans** : ~12-15 répliques + b-roll (bière qui trinque, bière dans l'évier, ventre, balance, vin, vignes, flacon). 96 vidéos → taux ≈ 5-7 générations / plan (déduit : lancements en lot ×N puis reprises).
- **Reprises notables** :
  - Répétitions de mots : prompt v1 « exactly once, with no repeated words » → v2 « exactly once, word for word, never repeating any part of it » / « each sentence said only one time » (même réplique « Attends, la Légion fait son propre vin ? » relancée). Défaut déduit : le moteur bégaye/répète une phrase.
  - Cigarette (3 versions) : v1 « flicks the cigarette away… falls on the pavement out of the frame » → v2 TIMELINE à la seconde « From 0 to 6 seconds… At 6.5 seconds… clearly throws the cigarette down… Only one cigarette, the same one » → v3 plan séparé en **kling3_0** juste pour l'écrasement : « it clearly falls and lands on the stone pavement just in front of his right boot… crushes it with one slow twist… Only one cigarette ». Défaut : geste d'objet non exécuté / objet dupliqué → découpage en timeline puis changement de moteur pour l'action physique.
  - Canette : « The can stays the same can, same size and logo, only one, held by the same hand. » (objet qui mute).
  - Flacon en main : « the teal label toward the camera; it never changes, never duplicates » + « In the first second THE COLONEL raises his eyes from the bottle to the journalist » (regard).
  - B-roll Kling : « Constant gentle movement from the first to the last frame, never still… the label never changes » (défaut déduit : clip figé).
- **Structure de prompt vidéo parlée (observée, très stable)** : « Use the image as the opening frame. In a single continuous shot, no scene cuts. Static camera… » / PEOPLE (« only these two men, each appears once, no one else enters the frame, both keep their place ») / EYELINES (« never looks at the camera ») / [PERSO] VOICE (« not an actor and not a voice-over… Recorded live in the street. Everyday spoken French from France, standard accent ») / ACTION (« after the line he keeps his eyes on the journalist, still breathing, eyes alive ») / LINE (« says…, exactly once…, finished before the fourth second: « … » ») / AUDIO (« Only this line is spoken, by X only… No music. No subtitles, no on-screen text, no captions. »). L'interlocuteur muet : « he listens, does not speak, his mouth stays closed ».
- **Images** : « Candid smartphone photo… natural skin texture, no filter, no retouching », « An ordinary invented man, not resembling any actor or public figure », « No text, no logo », bouteilles « without labels »/« plain blank cream label », « Not obese ». Composite : « Exactly two people, each with two arms and two hands. »

## 2. C-LA-GARDE-DE-LUCAS-CHANSON (162e9ec2) — 07/12/2026
- **Type** : comédie musicale / clip chanté, 3D stylisé façon film d'animation (« Stylized 3D animated feature film »). Histoire père/fils/avocat chauve (garde d'enfant), persos qui **chantent** les répliques en lip-sync sur une piste audio.
- **Chiffres (observé)** : 45 assets = 32 vidéos + 13 images, 0 audio dans le projet (les pistes chantées sont passées en « audio reference », uploadées ailleurs). Pas de review/like. Session courte (12:29 → 13:33) : déduit = projet de reprises/compléments d'une prod existante (images référencent « image 1 » = frames déjà faites).
- **Moteurs** : images `nano_banana_flash` (édition de frames existantes) ; plans chantés **`seedance_2_5` avec audio de référence** ; plans muets d'action `kling3_0`.
- **Prompt lip-sync chanté (observé)** : « Use the start image as the first frame; keep the characters, outfits, framing… exactly as the start image. The audio reference is the father's own singing voice: … sings these exact French words, perfectly lip-synced to the audio, every syllable matching from the first frame: « … ». The boy… with his mouth closed. Single continuous shot, no cuts. No music, no subtitles, no on-screen text. »
- **Reprises notables (seedance)** :
  - Débit : v1 « perfectly lip-synced » → v2 « sings these exact French words **at the same (brisk) pace as the audio**… » (défaut déduit : désynchro/débit trop lent).
  - Fin de plan : ajout « **then closes his mouth** with a warm proud smile **until the end** » (la bouche continuait à bouger après la réplique).
  - Cadrage : « The camera stays close on his face and chest the whole shot… **it never pulls back and never widens** » (dézoom intempestif).
  - Flacon : « The bottle and its label never change shape or text », « label toward the camera ».
- **Reprises notables (kling, plan « ancien gros ventre »)** – 3 versions : v1 « mimes the huge round belly… His jacket stays flat » → v2 « traces a big imaginary round shape in the air… **The lawyer's body never changes: his stomach stays completely flat… nothing inflates** » → v3 action simplifiée « pats his flat stomach twice… turns sideways… **nothing inflates, no motion lines, hands stay below shoulder height** ». Défaut déduit : le moteur gonflait littéralement le ventre quand on mime un ventre ; solution = simplifier l'action. Frame refaite aussi : « hands about forty centimetres away from his flat stomach… The empty space… must be clearly visible ».
- **Plans muets Kling (observé)** : « Keep the characters, outfits, framing and setting exactly as the start image. Constant movement from the first to the last frame, never still. [mouvement caméra]. Action: … Mouths closed. Silent. No subtitles, no added text. » ; « Papers stay blank, no readable text ».
- **Images** : « Exactly two arms, two hands », « No brand, no logo », « Mouth closed », composition décrite en 3 étages « Composition: top… middle… bottom… », édition ciblée « Keep image 1 exactly… Only change the bald lawyer ».
- Taux de reprise (déduit) : ~32 vidéos pour ~12-15 plans ≈ 2-2,5.

## 3. C-FAQ-LYMPHE-4Q (27707242) — 02/12/2026
- **Type** : UGC réaliste « FAQ » face caméra : un « docteur » ~60 ans en blouse blanche répond à 4 questions sur la lymphe/rétention d'eau, + inserts femme 50+ (ventre, bague serrée, miroir) + visuel 3D hologramme (corps bleu wireframe, contour orange).
- **Chiffres (observé)** : 219 assets = 155 vidéos + 64 images. **5 vidéos gemini en statut `nsfw`** (refusées par le filtre). Pas de review/like.
- **Moteurs** : images `nano_banana_flash` (avec le **packshot produit injecté en référence** `<<<media_id>>>` de la boîte teal et du flacon ambré) ; parlé `gemini_omni_flash_1_2` ; inserts muets `kling3_0` ; **`flux_3_video_edit`** pour retirer des sous-titres d'une vidéo hologramme existante (« Remove all the white caption text from the video. Erase every letter completely. Keep everything else exactly identical… »).
- **Persos (observé)** : 3 options de docteur 59-61 ans générées au même moment (variations calvitie/lunettes/barbe), même tenue, même mur, même pose boîte. Puis éditions « Keep image 1 exactly… Only change his pose » pour les variantes (boîte à 2 mains, boîte + flacon).
- **Reprises notables** :
  - **Filtre NSFW** : la réplique « Avec la ménopause, vos hormones font ralentir votre lymphe » → 2 générations `nsfw`, puis ajout de « A friendly wholesome wellness tip video about water retention » → encore `nsfw` ; test minimal « Je vous explique vite. » qui passe ; texte final réécrit sans « ménopause/hormones » (« Oui. Après cinquante ans, votre lymphe devient faignante. ») avec en-tête « A friendly everyday wellness video ». Déduit : certains mots santé/corps (ménopause, hormones) déclenchent le filtre de gemini_omni → reformuler le texte, pas le style.
  - **Accent** : « standard metropolitan accent from Paris, **absolutely not Québécois, not Canadian French** » (le moteur partait en accent québécois).
  - **Dernier mot avalé** : « pronouncing every word clearly including the last word « faignante » in full ».
  - Objet en main : « Her hands hold nothing » ; miroir : « Only one woman, no mirror » ou « Her reflection moves exactly with her ».
  - Produit : « label facing the camera », « real sizes: the bottle is smaller than his hand and shorter than the box ».
  - Réplique coupée en deux clips : « He continues his sentence to the camera… » (phrase longue scindée en 2 plans ≤5 s).
  - CTA : « his index finger points down toward the bottom edge of the frame » sur « cliquez sur le lien juste en dessous ».
- **Kling inserts (observé)** : « Handheld smartphone video, real footage look. Keep the woman, her clothes, the bedroom and the framing exactly as the start image. Constant natural movement from the first to the last frame. Slight handheld sway. Action: … Only one woman. Silent. »
- Taux de reprise (déduit) : ~155 vidéos pour ~25-30 plans ≈ 5.

## 4. C181-FLACON-VEXE (46fffb80) — 11/12/2026
- **Type** : mascotte produit qui parle (le flacon Lynaé « vexé » : offre 2+1 / colis, thème Noël), 3D cartoon matériaux réalistes, mini-apothicairerie, bokeh guirlandes.
- **Chiffres (observé)** : 72 assets = 41 vidéos + 31 images ; ≥3 images en statut `failed`. Session ~30 min (06:49 → 07:20).
- **Moteurs** : images `nano_banana_flash` avec **2 refs produit réelles** (`<<<55e5d7da…>>> <<<7a3fc286…>>>`) + « two reference shop images » (style) ; vidéos 100 % **`seedance_2_5` avec audio de référence** (voix pré-générée). **Workflow brouillon → final** : ~15 vidéos finales = « Finalize this draft in 1080p, identical motion, timing and audio. » (observé) → les plans sont d'abord validés en brouillon basse déf puis upscalés/finalisés.
- **Design mascotte (observé)** : « The bottle IS the character: two big white eyes… thick dark eyebrows sitting on the upper part of the label, a large wide very expressive mouth with soft flesh-coloured clay lips… leaving the brand name readable; two arms and two short legs in smooth orange-brown modelling paste… exactly two arms, two hands ». Voisins : « identical real Lynaé bottles without face or limbs… same size as the hero ». 2 options générées (même prompt ×2).
- **Prompt seedance (observé)** : « 3D cartoon product-mascot animation, keep the drawing, characters, label and framing exactly as the start image. One single continuous shot, no cuts, [caméra]. The bottle character speaks the reference audio exactly, word for word, in French: its clay-lipped mouth is perfectly lip-synced… **mouth closed when the audio is silent**. [jeu calé sur des mots : « on « Mais regarde » its eyes pop wide open »]. Constant lively movement from the first to the last frame. Neighbour bottles stay perfectly still, no face, no limbs. The label never changes, never morphs. Only the reference audio voice, no other voice, no music. No subtitles… »
- **Reprises notables** :
  - **Nez parasite** : dernière version ajoute « The character has **NO NOSE at any moment**: only eyes, eyebrows and clay lips on the smooth dark amber glass ».
  - **Mots sautés** : « speaks the reference audio exactly » → « says in French, fast and panicked, **every single word**: « … », in the same voice as the reference audio » (texte réécrit dans le prompt en plus de l'audio).
  - Voisins qui s'animent : « The other bottles never get faces or limbs ».
  - Étiquette : « The label never changes, never morphs » systématique.
- **Astuce de jeu (observé)** : ancrer chaque geste sur un segment de texte (« On « si tu prends deux de mes voisins » it points at… ; on « dans le même colis » both hands press down… »).
- Taux de reprise (déduit) : ~13-15 plans, ~26 brouillons + 15 finalisations → ~1,7 brouillon/plan ; très bas grâce au brouillon.

## 5. C-PERE-NOEL-GONFLE (5467626e) — 10/12/2026
- **Type** : fiction muette 3D stylisée (film d'animation) en **plans multi-shots**, Père Noël « gonflé » → transformé (minceur), lutin, enfants, Mère Noël qui sort le flacon. Sans dialogue : bruitages seuls (voix off/musique ajoutées au montage, déduit).
- **Chiffres (observé)** : 47 assets = **7 vidéos** + 40 images. Ratio très bas de vidéos : chaque vidéo = une séquence de 6 à 16 s multi-plans.
- **Moteurs** : images **`seedream_5_5`** (character sheets + location sheets) ; vidéos **`magi_2`** (multi-références, multi-shots horodatés).
- **Méthode (observée)** : 1) rendus persos en pied « Full-length character render, in exactly the same stylized 3D animated feature film look as the attached image (style only, not the same person)… on a seamless light grey studio background » ; 2) **location sheets** « a 2 by 2 grid with thin white separators showing this same roof from four camera positions with identical layout » ; 3) vidéo magi_2 avec bloc REFERENCES numérotées (« Images 1-2 Santa…, Image 3 the workshop… »), bloc SANTA (description répétée + « Keep him exactly like the sheets, always bloated in this clip »), STYLE, **SHOTS horodatés** (« 0.0-1.5s: Wide shot… 1.5-3.0s: Low angle… »), AUDIO.
- **Formulations clés (observé)** : « **The sheets are references only: never show a sheet, a grid or a grey background.** » (défaut déduit : la planche de référence apparaissait dans la vidéo) ; « The two children appear once each, no other people » ; « Mrs Claus appears only from 7.0s, Santa is the only man » ; « hard cuts between shots, constant movement in every shot, never still » ; « AUDIO: sound effects only, punchy and cartoon-timed to every action, no music, no voices, no speech, no singing ». Produit : « The product bottle is <<<55e5d7da…>>>, label never changes… label facing camera ».
- **Reprises notables** : séquence « Père Noël transformé dans l'allée » d'abord intégrée dans un multi-shot 5 plans de 9 s (11:14), puis **refaite seule en « ONE SINGLE CONTINUOUS SHOT with no cuts at all: the camera tracks backward smoothly… for the whole 5 seconds »** (11:27), avec renfort « Keep him exactly like this, **never fat** » et « with room to spare on both sides ». Déduit : en multi-shot, le perso dérive vers sa version « avant » (gros) ou les plans se mélangent → isoler le plan critique en plan unique.
- Taux de reprise (déduit) : 7 vidéos pour ~6 séquences ≈ 1,2 (très faible) — magi_2 multi-shots = peu de clips mais longs.

## 6. C-JOURNAL-21-JOURS-VENTRE (635b4c7a) — 08-09/12/2026
- **Type** : UGC réaliste « journal de bord » (femme 55 ans, Hashimoto/ménopause, selfie miroir salle de bain + canapé, mètre ruban, Jour 1 → Jour 21). Adaptation d'une créa existante (déduit : 1re image = « Edit image 1… Erase the white subtitle text. Replace the woman by a different real woman »).
- **Chiffres (observé)** : 343 assets = 163 vidéos + 180 images. Plus gros projet du lot.
- **Moteurs** : images `nano_banana_flash` (édition/frames), **`text2image_soul_v2`** (photos de référence perso réalistes), **`gpt_image_2_6`** (plan avec chiffres lisibles du mètre ruban) ; vidéos `gemini_omni_flash_1_2` (parlé), `kling3_0` (inserts mains), **`flux_3_video_edit`** (retouche d'objet sur une vidéo validée).
- **Persos (observé)** : 3 options « Natural reference photo of an ordinary French woman aged 55, waist-up… plain off-white wall… real skin texture with pores and a few sun spots, no makeup » en soul_v2 + 3 options nano_banana en édition d'une frame existante.
- **Voix** : 1er lot = même réplique ×3 avec 3 voix décrites (« warm, slightly husky low voice, confiding » / « low, calm, slightly raspy… matter-of-fact »…), puis voix fixée.
- **Reprises notables** :
  - **Accent** : v1 « standard Parisian accent » → vfinale « a 55-year-old Parisian woman born and raised in Paris, speaking standard metropolitan French **exactly like a TV presenter from France 2**, with Parisian vowels and intonation; **absolutely not Canadian, not Quebec, not Belgian, not Swiss, no regional accent** ».
  - **Voix plate** : ajout « Her voice is expressive and alive: pitch, pace and energy change with the emotion, never flat or monotone » + bloc **EMOTION** (« hopeful but weary, a small sigh before "Hashimoto" », « a proud little lift on the number »). Même réplique générée avec 2 émotions différentes.
  - Fin de réplique : « fully finished before the fourth second, **then she stays silent and smiles** ».
  - Objet tenu : « Her left hand keeps pinching the two ends of the tape measure at the front of her belly the whole time ».
  - Mains (kling) : « exactly two hands, **one thumb on each hand, five fingers on each hand** ».
  - **Chiffres lisibles** → changement de moteur image vers gpt_image_2_6 : « the graduation "88", which is large, sharp and perfectly readable, with the neighbouring marks 87 and 89… Only the printed tape numbers as text. »
  - **Retouche vidéo (flux_3_video_edit)** : v1 « Remove the sunglasses hanging on the front of her… t-shirt… Keep everything else exactly identical » → v2 ajoute « **Do not add any text, captions, subtitles or letters anywhere. Keep every other pixel identical** » (déduit : l'éditeur ajoutait du texte). Permet de sauver une vidéo parlée réussie au lieu de la regénérer.
- NB : ici « ménopause » dans la réplique **n'a pas** déclenché de NSFW (statut completed), contrairement au projet 3 → le déclencheur probable y était « hormones » / contexte médical (déduit, non certain).
- Taux de reprise (déduit) : ~163 vidéos pour ~25-30 plans ≈ 5-6.

## 7. C-CUISSES-6-SEMAINES (74c58322) — 09/12/2026
- **Type** : UGC réaliste témoignage selfie canapé (femme noire française 47 ans) « avant/après 6 semaines, -5 cm par cuisse » + inserts muets (mains, cuisse en gros plan, jean boutonné, flacon) + mini-drama (photo de mariage retournée, alliance retirée).
- **Chiffres (observé)** : 149 assets = 78 vidéos (≈37 gemini parlées, 41 kling muettes) + 71 images. Prod sur ~1 h 15 (02:05 → 03:18).
- **Moteurs** : `gemini_omni_flash_1_2` pour toutes les répliques face caméra ; `kling3_0` pour tous les inserts muets ; images `nano_banana_flash` (non détaillé).
- **Prompt gemini (observé)** : LOOK / PERSON / VOICE (« ordinary 47-year-old woman from Paris, not an actress and not a voice-over… confiding to a girlfriend… standard Parisian accent, **absolutely not Canadian or Quebec French** ») / **EMOTION** (« matter-of-fact, then proud on the second sentence ») / ACTION / LINE / AUDIO. Lancement en lot : 12 clips à 02:12:23 (≈ toutes les répliques d'un coup, plusieurs prises chacune).
- **Reprises notables** :
  - Dernier mot avalé : « pronouncing the last word 'cuisse' in full ».
  - **Mots santé reformulés** (déduit) : « complexe drainant » au lieu du nom de produit dans la bouche du perso.
  - Kling – corps qui change : « Her body never changes » (jean/silhouette), « The skin stays perfectly smooth. One hand only. » (gros plan cuisse : peau qui se déforme / mains en trop).
  - Kling – objet : « The bottle stays in her hand the whole time and never changes shape, size or label », « dropper cap staying on the bottle. The box stays on the counter. One hand only. »
  - Photo encadrée : « The photo in the frame never changes » (deux variantes d'action du même plan : « lips tremble, a tear… turns the frame over » vs « shakes her head… flips the frame face down… with a sharp, hurt gesture »).
- **Kling muet (observé)** : « Real phone footage on a tripod, candid UGC. Keep the woman, the bedroom… exactly as the start image. [Action]. Exactly two hands. Constant movement. Silent. No subtitles, no added text. »
- Taux de reprise (déduit) : ~78 vidéos pour ~20 plans ≈ 4 (prises multiples lancées d'emblée, 2-4 par plan).

## 8. C-LE-GRINGALET (96d90799) — 09/12 puis 16/12/2026
- **Type** : drama 3D stylisé (film d'animation) muet, cible homme : gros homme de 45 ans quitté / trompé par sa femme (prof de zumba « gringalet »), regrets, transformation après 6 semaines. Voix off/musique au montage (déduit : tous les clips « Silent, no music, no text »). 2e session le 16/12 = reprises/variante (main en craie sur legging, scène réserve de gym).
- **Chiffres (observé)** : 142 assets = 39 vidéos + 103 images. 100 % des vidéos en **`magi_2`**.
- **Méthode (observée)** : character turnaround + face/expression sheet par perso, location sheets, props sheet ; prompts magi_2 longs = REFERENCES numérotées + STYLE + **SHOTS horodatés au dixième** (« 0-2.4s… 2.4-4.9s… 4.9-5.9s… », jusqu'à 8 plans/16 s) avec « **hard cuts exactly at the timecodes** » (timecodes calés sur la voix off, déduit).
- **Reprises / corrections notables** :
  - Planche visible : « never show a sheet, **grid, split panels** or a grey studio background » (version enrichie de la formule).
  - Ethnie/figurants : « Keep every character's face, body, hair and clothes exactly as in their sheets; **all characters are white French people** » ; « the white French customers ».
  - **Transformation exagérée** : « Keep his body exactly as in Image 1: a solid strong heavyweight man of 45, normal thick arms, **never a bodybuilder, no bulging muscles, no huge biceps, no visible abs** ».
  - Scène sensible : « **Both stay fully dressed** » (baiser sur tapis de gym) → précaution filtre/plateforme.
  - Détail récurrent : « The handprint keeps exactly the same shape, size and place, always clearly visible » ; 2 versions (« steps slowly into the hallway » → « stands almost still… shifts her weight ») = action réduite pour stabiliser le détail.
  - Insert produit : « Macro: the honey-coloured drop swells at the tip of the glass pipette… The label never changes or morphs. »
- Taux de reprise (déduit) : 39 vidéos pour ~10-12 séquences multi-plans ≈ 3-4 ; lancements groupés de 10 clips à 10:12.

## 9. C-LES-3-MYTHES (a64a9c1f) — 10/12/2026
- **Type** : UGC réaliste multi-intervenantes « 3 mythes » : podcast (Valérie 52 ans, infirmière ~48 ans), micro-trottoir (Monique 68 ans), lifestyle canapé (Françoise 65 ans). Chaque perso dit 1 réplique courte ; flacon tenu en main pour l'experte.
- **Chiffres (observé)** : 94 assets = 67 vidéos + 27 images. Toutes les vidéos observées en `gemini_omni_flash_1_2` ; images `nano_banana_flash` avec produit en référence (« the product bottle from image 1, identical label… at its real small size (about 11 cm tall with the dropper, smaller than her hand) »).
- **Décor avec texte voulu (observé)** : « a glowing sign that reads exactly "LA VRAIE CAUSE"… No other text » ; « three stacked words that read exactly "ÉQUILIBRE" "DOUCEUR" "ÉNERGIE" ».
- **Prompt gemini = version la plus aboutie du lot (observé)** : LOOK (« Consider micro-detail, expression and timing; everything stays entirely natural and human ») / PERSON (prénom en capitales, « Exactly two hands, five fingers each. **She is the only person who speaks.** ») / VOICE (« **The voice clearly matches her age and face. Real emotion you can hear, never neutral, never flat, with natural rises and falls**… standard Parisian accent, **never a Québécois accent** ») / EMOTION (« The emotion shows on her whole face and body, not only in the voice ») / ACTION (geste calé sur un mot : « shrugs… on « Y'a rien à faire » » ; « **After the line her mouth closes and she stays in the emotion, breathing, until the last frame** ») / LINE (« **ONE TIME ONLY, never repeating any part of it, finished before second N** ») / AUDIO (ambiance du lieu : « light distant chatter and footsteps only »).
- **Reprises notables** :
  - **Prononciation de la marque** : dernier clip (09:36, reprise isolée) ajoute « **The brand name Lynaé is pronounced "li-na-É".** » + « the bottle never changes ». Défaut déduit : « Lynaé » mal prononcé.
  - Voix trop jeune/neutre → « The voice clearly matches her age and face » + « never neutral, never flat ».
  - Répétitions → « a single time » répété dans LINE et AUDIO.
- Durées : « finished before second 4/5/7/9 » adaptées à la longueur de la réplique (~2,5 mots/s, déduit).
- Taux de reprise (déduit) : 67 vidéos pour ~15 répliques ≈ 4-5 (lots de 15 clips lancés en 1 min à 09:02-09:03).

## 10. C-PAPA-FATIGUE (b6c3c1ef) — 08/12/2026
- **Type** : drama familial 3D stylisé (« wholesome animated family film ») : papa 42 ans fatigué/ventre, fils Mathis 7 ans qu'il délaisse (match de foot, dessin), chien rose « gonflé ». Adaptation d'une créa existante (« Edit image 1… Erase every letter of the white text and subtitles… Change only the man »).
- **Chiffres (observé)** : 258 assets = 117 vidéos (24 gemini, le reste `magi_2`) + 141 images. **15 générations `nsfw`** : 5 images nano_banana, 9 vidéos gemini, 1 magi_2.
- **Moteurs** : images `nano_banana_flash` ; parlé `gemini_omni_flash_1_2` (abandonné en cours de route) ; muet `magi_2` (majorité).
- **Reprises notables** :
  - **Filtre NSFW avec un enfant à l'écran** : clips gemini où Mathis parle (« MATHIS sounds like a real seven-year-old French boy, not an adult imitating a child ») ou où le papa parle avec « a small child's hand with a toy car at the left edge » → `nsfw` malgré l'en-tête « A wholesome animated family film ». Même un plan muet magi_2 « The little boy sits alone in the grass hugging his knees » → `nsfw`. Images d'édition du papa (« big round beer belly… never a pregnancy look ») → `nsfw` aussi. Déduit : enfant + corps/ventre/tristesse = risque filtre élevé ; la prod a basculé ensuite sur magi_2 muet (≈93 clips) avec la voix probablement en voix off au montage. **Règle pour l'IA : éviter de faire parler un enfant à l'écran dans gemini ; prévoir le plan muet + VO ; budgéter les refus.**
  - Ventre : « never a pregnancy look » (ventre d'homme interprété comme grossesse) ; chien : « Its body never grows ».
  - Mains/feuille : « His two hands stay still at the bottom corners of the paper, one thumb each on the front, fingers behind the paper. The drawing never changes. »
  - Regard : « the dad keeps his heavy eyes on the TV off screen the whole time, he never looks at the camera ».
- **Prompt muet magi_2 en image-to-video (observé)** : « Wholesome animated family film, stylized 3D. Keep the [X], drawing style and framing exactly as the start image. Constant gentle movement from the first to the last frame, never still. [Caméra]. [Action]. No one speaks. No subtitles, no added text. » → magi_2 utilisé aussi en plan unique, pas seulement en multi-shot.
- Taux de reprise (déduit) : ~117 vidéos pour ~20-25 plans ≈ 5 (dont refus filtre). Lot de 15 clips magi_2 en 1 min (08:23).

## 11. C-SUPER-BIERE-HOMME (be2d8837)
**Observé**
- 108 assets : 44 vidéos (100 % kling3_0, aucune voix générée dans la vidéo), 64 images (nano_banana_flash), 1 asset nsfw/failed (non identifié). Aucun review status ni like. Production en une matinée (10/12, 04:31 → 05:18).
- Démarrage par un lot de 5 images en 13 s : **fiche perso + décor vide** (« Character sheet… Left half: three full-body views… Right half: six head close-ups with expressions… Flat light grey background, no labels, no text » ; « Empty location… Nobody in the scene… No text, no signs »). Ici la fiche est faite avec nano_banana (pas seedream).
- Frames : « The man from image 1 (same face, red polo, big round belly…) sits at the grey picnic table of the garden bar from image 2 » → **référencement par numéro d'image** (image 1 = perso, image 2 = décor).
- Plans « métaphore produit » sans flacon : cônes-filtres géants, mortier de plantes, cascade de bière « a thin trickle of crystal-clear beer », calendrier flottant.
- Lot de ~10 clips kling lancé en même temps (05:02:12–13), puis reprises ciblées.
- Paire de reprise (dérive du corps, l'homme regrossit alors qu'il est censé être mince) :
  - v1 « Slim man with a completely flat stomach, his body shape never changes during the clip… »
  - v2 « The slim man keeps **exactly the same slim body as the start image for the whole clip**: completely flat stomach, red polo hanging straight down… Constant gentle movement… »
- Objet à chiffre : « The floating calendar bobs gently, **its number never changes** ».
- CTA : « points down twice with his left index finger toward the bottom of the frame, the bottle stays raised, label never changes ».
- Gag : « the red button that popped off his chest flies straight at the camera ».

**Déduit**
- Format voix off + clip muet : tout en kling, ce qui supprime les problèmes de voix et d'accent. Taux de reprise faible (~44 clips pour ~12-15 plans, environ 3 par plan).
- La reprise efficace **ancre l'état du corps sur la start frame** (« same … as the start image ») au lieu de le décrire de nouveau.
- 1 seul perso, sans options multiples visibles (pas de 3 propositions).

## 12. C-INFIRMIERE-60-JOURS (de17e710)
**Observé**
- 134 assets : 51 vidéos (100 % magi_2, toutes muettes « Silent. No subtitles, no added text »), 83 images (nano_banana_flash). 0 nsfw/failed. Aucun review/like. Une seule matinée (02/12, 04:24 → 08:09).
- Les vidéos sont lancées **en rafales** : ~12 clips à 05:38:48, ~4 à 05:39:27, ~12 à 05:40:46 (= 1 clip par plan, tous les plans en parallèle), puis des reprises isolées (05:44, 08:09).
- Les persos démarrent par un lot de 6 fiches en 1 s : « Image 1 is a **STYLE reference only**: copy its exact 3D animated feature film rendering… **Do not copy its characters** », puis une fiche structurée Subject/Face/Eyes/Hair/Silhouette/Wardrobe/Pose/Camera/Background, avec « exactly two arms, two hands », « No small children », « white European ».
- Option de perso corrigée par une édition ciblée : « Edit image 1. Keep everything exactly the same… **Only change the woman on the right**: she becomes a white European French woman of 50… ».
- Avant/après par édition : « Only two changes: 1) her belly becomes a soft bloated tummy that sits LOW… **not a pregnancy bump, not obese**. 2) **remove every letter from the white cardigan**… The badge stays a tiny unreadable card. »
- Version « après » : « Same woman as image 1, **60 days later**: exactly the same face identity… What changes: her tummy is noticeably flatter (a real 52-year-old woman, soft natural curves, **not a model**)… »
- Gabarit vidéo constant : « Keep [X] exactly as the start image. **One single continuous shot, no cuts, constant (gentle) movement from the first to the last frame, never still.** Camera: … Action: … Silent. No subtitles, no added text. »
- Reprises :
  - visage : « her face **never becomes younger or rounder** », « same eye size »
  - jambes : « The legs **never get bigger** » (plan de dégonflement)
  - pendule : « the clock face keeps only the numbers 1 to 12 »
  - logo : « no logo » sur la voiture au caducée
  - foule : « only these three people »

**Déduit**
- Narration en voix off et tout le reste en magi_2 muet utilisé comme simple image-to-video : la machine peut lancer tous les plans d'un coup, puis ne refaire que les ratés.
- Défauts typiques de magi_2 : rajeunissement ou arrondi du visage (style 3D), gonflement inverse lors d'une transformation, chiffres d'horloge inventés.
- Les lettres et logos apparaissent sur les vêtements dès la fiche : il faut les nettoyer au stade image, pas en vidéo.

## 13. C-COU-GONFLE-HASHIMOTO-WAN (e8f71d7c), le projet le plus récent (14/12)
**Observé**
- 50 assets : 42 vidéos (**100 % happy_wan**), ~7 images (nano_banana_flash), **1 audio elevenlabs_music_v2_5** (musique de fond). 0 nsfw/failed. Fabriqué en 32 min (11:56 → 12:28).
- Style : gravure ancienne sépia avec une seule couleur d'accent, répété en tête de CHAQUE prompt vidéo : « Antique engraving illustration exactly like the reference images: pen and pencil drawing on ivory-beige paper, dense fine brown cross-hatching… **Never a photo, never 3D, never a coloured cartoon.** »
- Fiche perso : 3 bustes (profil, 3/4, face) « same face, same hair, same blouse. **No text, no labels, no numbers, no letters anywhere.** »
- Flacon via `<<<55e5d7da…>>>` redessiné dans le style : « the label kept fully legible. The ONLY colour in the whole image is the teal green of the label ». En vidéo : « preserve its shape, its black dropper bulb and its teal green label with its text exactly… **never move, never change, never morph from the first to the last frame** ».
- Rôle des références déclaré explicitement : « Image 1 = the woman…, image 2 = how her lower face looks when puffy, image 3 = her living room ». Une référence de mise en page fuit : « Image 3 gives only the layout of the stacked panels; **never draw the man of image 3** ».
- Texte voulu : uniquement manuscrit et cité, puis « No other text » (« Handwritten in brown ink… "Étape 3" », « "lymphe" », « "Cas 1"…"Cas 5" » avec un timing 0-2.5s / 3-5s / 5.5-9s dans un seul plan).
- Paire de reprise « Étape 3 » (double menton pas assez visible) :
  - v1 11:59 « a soft double chin **starts to show**… realistic, never caricatural »
  - v2 12:28 « Image 1 = the woman **exactly as she looks now**: puffy round face, a thick soft double chin… The face is **clearly puffy like image 1**… her arms and shoulders stay slim »
  - La correction passe par une **image de l'état cible** en référence, pas par un adjectif plus fort.
- Garde-fous corps : « never caricatural, never obese », « her arms and shoulders stay slim ».
- Musique : « Discreet instrumental background bed for a calm educational voice-over ad… ~80 bpm, no drums, no vocals, no big build-ups, stays in the background under a voice ».

**Déduit**
- C'est le process « oneshot » actuel : voix off séparée, plans muets en Happy Wan, rafales de ~8 clips lancés ensemble (12:06, 12:08, 12:23). Environ 3 clips par plan, ce qui reste bas.
- Le style non-3D exige de répéter le style et ses interdits (photo, 3D, cartoon) dans chaque prompt.

## 14. C-GINGEMBRE-YEYE (f20e8429), UGC réaliste avec un « grand-père chinois »
**Observé**
- 50 assets : 35 vidéos (gemini_omni_flash_1_2 en majorité, quelques kling3_0 pour les inserts produit), 15 images (nano_banana_flash). **4 nsfw**, tous gemini. Réalisé en 20 min (05:28 → 05:48).
- Toutes les frames sont des photos réalistes de téléphone : « Vertical 9:16 photo filmed with a phone on a tripod, natural skin texture, no filter, soft daylight… », « candid smartphone selfie… pores and fine lines, no filter, no retouching ».
- Les images contiennent des garde-fous de comptage : « exactly two hands », « exactly five fingers on that hand », « Exactly two people in the image », « No flag, no bottle, no product, no text or letters anywhere » (le produit est absent des plans où il ne doit pas être).
- Plan produit en image : box `<<<351c7bde…>>>` et flacon `<<<55e5d7da…>>>` « very close to the camera lens… Box front and bottle label face the camera, flat, sharp and readable… **Real window light on the box, no studio packshot look** ». En kling : « never rotating, never falling… Text on the box and label never changes, never morphs ».
- Le bloc VOICE est réécrit pour gagner en réalisme :
  - v1 « a soft low calm elderly voice, correct fluent French with a very light Chinese accent, never exaggerated »
  - v2 « sounds like an ordinary eighty-year-old man, **not an actor and not a voice-over**: … slightly veiled and dry, calm and unhurried, **small audible breaths**… **Recorded live in a quiet room with natural room acoustics** ».
- Durée de la réplique bornée : « exactly once, with no repeated words, **finished before second 8** ». Geste ancré sur un mot : « On « Les labos ne veulent surtout pas » … hush sign ».
- Perso muet dans un plan à deux : « her mouth stays wide open the whole time… **she never speaks and her mouth never closes**… he is the only one who speaks ».
- **NSFW** : 3 essais du CTA court seul « Cliquez maintenant sur le lien en bas pour prendre le vôtre... » (≤ 4 s) sont tous bloqués. Le CTA long, avec l'offre (« …moins quarante pour cent et deux flacons offerts… », ≤ 12 s), passe.

**Déduit**
- Le filtre gemini semble réagir au CTA court et injonctif seul (hypothèse « phrase de spam/arnaque »). Ce n'est pas prouvé, mais c'est reproduit 3 fois. Règle : au 2e nsfw sur la même réplique, fusionner ou rallonger la phrase au lieu de relancer à l'identique.
- Pas d'options multiples de perso visibles : il part d'une image 1 existante (le perso est réutilisé).

## 15. C-MEILLEUR-POTE (ff502f7e), drama 3D muet (16/12)
**Observé**
- 82 assets : 32 vidéos (**100 % happy_wan**), ~50 images (nano_banana_flash). **1 nsfw** (happy_wan). Durée : 05:03 → 06:56.
- Les fiches persos (homme, femme, l'ami « Fred », « Jojo ») et les décors vides sont lancés en rafale (~12 images en 7 s à 05:03). Gabarit de fiche : « Render style: … exactly the rendering style of image 1… **Do not copy the man in image 1: a completely different person.** » puis Subject/Face/Hair/Wardrobe/Pose/Camera/Background.
- Les vidéos sont des **séquences multi-références et multi-plans à timecodes** en Happy Wan (le rôle qu'avait magi_2 avant) :
  - structure « REFERENCES: Image 1 is… Image 5 shows… / STYLE: … hard cuts exactly at the timecodes… constant natural movement… Silent / SHOTS: 0.0-1.0s: … 1.0-3.8s: … »
  - séquences de 7 à 19 s, avec 4 à 8 plans chacune.
- Rappels fixes : « The sheets are references only: never show a sheet, grid, split panels or a grey studio background. All characters are white French people. »
- Dérive de cheveux corrigée : « shaved bald head » (05:40) devient « **completely shaved bald head with no hair at all** » (05:49 et suivants).
- Produit, en référence par image : « Image 6 is the Lynaé bottle… teal label reading COMPLEXE DRAINANT. **In every shot where the bottle appears**, its teal label faces the camera… never moves, changes or morphs; **the bottle is small, it fits in a hand** ».
- Texte à l'écran voulu et cité : affiche « read exactly "PORTÉ DISPARU" », bulle SMS « named "Fred" that reads exactly "on se regarde le match samedi ?" ».
- **NSFW** : séquence d'adultère suggéré (« two silhouettes move under a white sheet in the bed… Fred's blue shirt lies crumpled on the floor »), bloquée **malgré « No nudity. »**
- Reprises tardives (06:36 → 06:56) en **plan unique depuis une start frame** pour les détails d'écran : « The photo on the screen never changes, never morphs », « the same photo stays frozen on screen ».

**Déduit**
- Les écrans de téléphone et les photos dans l'image se déforment en multi-plans. On les sort en plans uniques image-to-video avec une start frame validée.
- Les scènes de lit et de sexe suggéré déclenchent le filtre, même stylisées : il faut les remplacer par une métaphore (porte fermée, chemise au sol sans le lit).

---

# SYNTHÈSE DU LOT 1 (15 projets, 02/12 → 16/12/2026)

**Vue d'ensemble (observé)**
- 1 964 assets lus en métadonnées, dont 999 vidéos. Aucun review_status ni like n'est utilisé : le « gardé / jeté » n'est pas tracé dans Higgsfield. Une version gardée se reconnaît donc uniquement à ceci : c'est **la dernière version d'un plan**.
- Taux de reprise (vidéos générées / plans) :
  - ≈ 1,2 en multi-shot magi_2 (PÈRE-NOËL) ;
  - ≈ 1,7 avec brouillon seedance ;
  - ≈ 3 en muet kling / happy_wan / magi_2 ;
  - **≈ 4-7 pour les plans parlés gemini**, qui sont donc le poste le plus coûteux.
- Évolution des moteurs dans le temps : jusqu'au 11/12, gemini (parlé), kling et magi_2 (muet). À partir du 14/12, **happy_wan** pour tout le muet, y compris les multi-shots à timecodes. Aucun clip « Muse » n'apparaît dans ce lot.
- Les productions récentes sont rapides : 20 à 35 min par projet (YEYE, HASHIMOTO). Tous les plans sont lancés en rafale parallèle, puis seuls les ratés sont repris.

## (a) Défauts les plus fréquents, classés par nombre de projets touchés, avec la correction qui a marché
| # | Défaut | Projets | Correction qui a tenu (observée dans la version finale) |
|---|---|---|---|
| 1 | **Produit, étiquette ou objet qui mute, se duplique ou change de texte** (flacon, canette, verre, cigarette) | 12/15 | « The label never changes, never morphs » + « only one… the same one » + taille réelle « small, it fits in a hand / about 11 cm… smaller than her hand » + « label facing the camera ». Pour un geste complexe sur l'objet, un plan kling séparé et simplifié. |
| 2 | **Corps ou visage qui dérive** (ventre qui gonfle, ex-gros qui regrossit, transformation exagérée en bodybuilder, « grossesse », visage qui rajeunit, cheveux qui repoussent, jambes qui gonflent au lieu de dégonfler) | 10/15 | Ancrer sur la start frame : « keeps exactly the same … body as the start image for the whole clip ». Ajouter des négations ciblées : « never fat », « never a pregnancy look », « never a bodybuilder, no bulging muscles… no visible abs », « her face never becomes younger or rounder », « completely shaved bald head with no hair at all », « The legs never get bigger ». Si un mime déclenche le défaut (mimer un gros ventre), **simplifier l'action**. Pour un état cible, **fournir une image de cet état** plutôt qu'un adjectif plus fort (HASHIMOTO). |
| 3 | **Problèmes de parole** (gemini / seedance) | 9/15 (tous les projets parlés) | Voir les lignes 3a à 3f ci-dessous. |
| 3a | Répétition de mots ou de phrases | 4 | « exactly once, word for word, ONE TIME ONLY, never repeating any part of it », écrit dans LINE et redit dans AUDIO. |
| 3b | Accent québécois ou canadien | 4 | « speaking standard metropolitan French exactly like a TV presenter from France 2… absolutely not Canadian, not Quebec, not Belgian, not Swiss, no regional accent » |
| 3c | Bouche qui continue de bouger après la réplique, ou perso muet qui parle | 5 | « After the line her mouth closes and she stays in the emotion, breathing, until the last frame » ; « mouth closed when the audio is silent » ; « She is the only person who speaks » / « he listens… his mouth stays closed » |
| 3d | Voix plate, trop jeune ou « voix off » | 4 | « not an actor and not a voice-over… small audible breaths… Recorded live in a quiet room » + « The voice clearly matches her age and face. Real emotion… never neutral, never flat » + un bloc EMOTION |
| 3e | Dernier mot avalé, mots sautés | 3 | « pronouncing every word clearly including the last word « X » in full » ; seedance : réécrire le texte dans le prompt « every single word: « … » » en plus de l'audio |
| 3f | Marque mal prononcée | 1 | « The brand name Lynaé is pronounced "li-na-É". » |
| 4 | **Mains, doigts, nombre de personnes** | 10/15 | « Exactly two hands, five fingers each / one thumb on each hand » ; « Exactly two people » / « only these three people » / « each appears once, no one else enters the frame » ; « One hand only » pour les gros plans. |
| 5 | **Clip figé ou sans vie** | 9/15 (formule systématique) | « Constant (gentle) movement from the first to the last frame, never still » + une action secondaire (respire, cligne, neige qui tombe). |
| 6 | **Texte parasite, sous-titres, lettres sur les vêtements** | 9/15 | « No subtitles, no added text, no captions, no logo » dans chaque prompt. Texte voulu cité exactement + « No other text ». Pour nettoyer une frame : « remove every letter from… ». Pour une vidéo déjà réussie : flux_3_video_edit avec « Do not add any text… Keep every other pixel identical ». |
| 7 | **Contenu d'écran, de cadre, d'horloge ou de calendrier qui change** | 6/15 | « The photo on the screen never changes, never morphs », « its number never changes », « the clock face keeps only the numbers 1 to 12 ». Sortir le plan en plan unique depuis une start frame validée. |
| 8 | **Refus NSFW** | 6/15 (~30 refus) | Voir la note sur les déclencheurs ci-dessous. Correction : reformuler le texte, pas le style ; passer en muet + voix off ; remplacer la scène de lit par une métaphore. |
| 9 | **La planche de référence (sheet, grille, fond gris) apparaît dans la vidéo, ou le perso de la réf de style est copié** | 6/15 | « The sheets are references only: never show a sheet, grid, split panels or a grey studio background » ; « Image 1 is a STYLE reference only… Do not copy its characters » ; « Image 3 gives only the layout…; never draw the man of image 3 » |
| 10 | **Dérive en multi-shot** (perso qui revient à l'état « avant », plans mélangés) | 3/15 | Isoler le plan critique : « ONE SINGLE CONTINUOUS SHOT with no cuts at all ». |
| 11 | **Action physique non exécutée** (jeter, écraser, mimer) | 3/15 | Timeline à la seconde (« At 6.5 seconds… »), puis plan kling dédié à l'action seule. |
| 12 | **Caméra qui dézoome ou dérive** | 2/15 | « it never pulls back and never widens » / « almost static, very slight drift, no zoom » |
| 13 | **Figurants non conformes** (ethnie, ressemblance avec une star) | 4/15 | « All characters are white French people » ; « An ordinary invented man, not resembling any actor or public figure » |

Déclencheurs NSFW observés (le dernier point est déduit, non certain) :
- un enfant à l'écran, surtout s'il parle (gemini) ;
- « ménopause / hormones » dans une réplique gemini ;
- un lit avec des silhouettes sous un drap (happy_wan), même avec « No nudity » ;
- le CTA court « Cliquez maintenant sur le lien en bas… » seul, refusé 3 fois sur 3 (gemini), alors que la version longue avec l'offre est passée ;
- l'en-tête « wholesome » **ne suffit pas** à éviter le refus.

## (b) Formulations gagnantes à réutiliser telles quelles
**Clip parlé (gemini), gabarit complet** :
> Use the image as the opening frame. In a single continuous shot, no scene cuts.
> LOOK: Real phone footage on a tripod, steady framing, natural skin texture, no filter, soft daylight. Everything stays entirely natural.
> PERSON: [NOM], [âge, tenue, place]. Exactly two hands, five fingers each. [NOM] is the only person who speaks.
> [NOM] VOICE: [NOM] sounds like an ordinary [âge]-year-old [woman/man], not an actor and not a voice-over: [timbre], small audible breaths. The voice clearly matches [her/his] age and face. Real emotion you can hear, never neutral, never flat. Standard metropolitan French exactly like a TV presenter from France 2, absolutely not Canadian, not Quebec, not Belgian, not Swiss. Recorded live in [lieu] with natural acoustics.
> EMOTION: [émotion] — the emotion shows on the whole face and body, not only in the voice.
> ACTION: On « [mot] » [geste]. After the line [her/his] mouth closes and [she/he] stays in the emotion, breathing, until the last frame.
> LINE: [NOM] says to the camera, ONE TIME ONLY, word for word, never repeating any part of it, pronouncing the last word « [mot] » in full, finished before second [N]: « [réplique] »
> AUDIO: Only this line is spoken, by [NOM] only, a single time. [ambiance]. No music. No subtitles, no on-screen text, no captions.

Pour [N], compter environ 2,5 mots par seconde. Si la marque est dite : « The brand name Lynaé is pronounced "li-na-É". »

**Clip muet en image-to-video (kling, magi_2, happy_wan)** :
> [Style]. Keep [perso, tenue, décor, cadrage] exactly as the start image. One single continuous shot, no cuts, constant gentle movement from the first to the last frame, never still. Camera: [slow push-in / almost static, very slight drift, no zoom]. Action: [une action simple]. [Garde-fous : body/face/label never changes]. Silent. No subtitles, no added text.

**Séquence multi-plans (magi_2, puis happy_wan)** :
> REFERENCES: Image 1 is … Image N is … Keep faces, bodies and clothes exactly. The sheets are references only: never show a sheet, grid, split panels or a grey studio background. All characters are white French people.
> STYLE: [style], vertical 9:16, hard cuts exactly at the timecodes, constant natural movement in every shot. Silent: no music, no subtitles, no logos.
> SHOTS: 0.0-1.5s: … 1.5-3.0s: …

**Lip-sync sur audio (seedance)** :
> …speaks/sings the reference audio exactly, every single word: « … », at the same pace as the audio, perfectly lip-synced, mouth closed when the audio is silent… Only the reference audio voice, no other voice, no music.

Puis, une fois le brouillon validé : « Finalize this draft in 1080p, identical motion, timing and audio. »

**Fiche perso** :
> Image 1 is a STYLE reference only: copy its exact [style] rendering. Do not copy its characters.
> Subject / Face / Eyes / Hair / Silhouette / Wardrobe / Pose: neutral reference stance, front-facing, hands empty, exactly two arms, two hands / Camera: 50mm straight on, full body with feet in frame / Background: flat neutral grey studio backdrop. No text.

**Décor** : « Empty location… Nobody in the scene… No text, no signs. »

**Édition ciblée** : « Edit image 1. Keep everything exactly the same (…). Only change [X]. »

**Produit** :
> The exact product bottle <<<55e5d7da-c9a5-4b73-a07a-b4582a2fa9a2>>> … label facing the camera, flat, sharp and readable… at its real small size (about 11 cm tall with the dropper, smaller than her hand)… Real window light, no studio packshot look. The label never changes, never moves, never morphs.

**Texte voulu à l'écran** : « … that reads exactly "XXX". No other text. »

**Corps** :
> keeps exactly the same body as the start image for the whole clip
> never caricatural, never obese
> not a pregnancy bump
> never a bodybuilder, no bulging muscles, no visible abs
> nothing inflates, no motion lines

**Musique** : « Discreet instrumental background bed… no drums, no vocals, no big build-ups, stays in the background under a voice ».

## (c) Ce qui a provoqué les changements de moteur
1. **Action physique précise** (jeter, écraser, manipuler un objet) ou **plan muet** : on passe de gemini à **kling3_0**, et plus tard à happy_wan. Gemini garde uniquement « parler + petit geste ».
2. **Refus NSFW répétés avec un enfant à l'écran** : on passe de gemini parlé à **magi_2 muet + voix off** (PAPA-FATIGUE, 9 refus gemini).
3. **Chiffres ou graduations lisibles dans l'image** : on passe de nano_banana à **gpt_image_2_6** (mètre ruban « 88 »).
4. **Photo réaliste de référence pour un persona UGC** : **text2image_soul_v2**. Pour les planches multi-angles et les grilles de décor : **seedream_5_5** (sinon nano_banana suffit).
5. **Dérive d'un perso ou d'un détail dans un multi-shot** : multi-shot magi_2 / happy_wan, puis **plan unique**.
6. **Clip parlé réussi mais avec un défaut local** (lunettes, sous-titres) : **flux_3_video_edit**, au lieu de tout régénérer (et donc de risquer la voix).
7. **Lip-sync sur une voix ou une chanson imposée** : **seedance_2_5** avec audio de référence. Brouillon d'abord, puis « Finalize in 1080p » pour ne payer la HD que sur un plan validé.
8. Changement global (observé, cause déduite = coût et stabilité) : magi_2 et kling sont remplacés par **happy_wan** pour le muet à partir du 14/12.

## (d) Ce qu'une IA autonome doit vérifier elle-même sur chaque image et chaque clip
**Sur chaque image (start frame, fiche)** :
1. Compter les personnes (= le nombre prévu), les mains (2 par personne) et les doigts (5).
2. Aucun texte, lettre ou logo non voulu (y compris sur les vêtements et badges). Le texte voulu doit être exact, caractère par caractère.
3. Produit :
   - étiquette face caméra, lisible et identique à la réf ;
   - un seul flacon ;
   - taille réelle (plus petit qu'une main) ;
   - absent des plans où il ne doit pas être.
4. Identité : visage, âge apparent, coiffure ou calvitie, tenue et corpulence conformes à la fiche. L'état (avant / après) doit correspondre au plan.
5. Style identique à la réf de style. Le perso de la réf de style n'est pas copié. Aucune planche, grille ni fond gris.
6. Garde-fous filtre : pas d'enfant si le plan est parlé ; pas de lit ni de nudité suggérée ; pas de ventre « grossesse » chez un homme.
7. Le cadrage 9:16 laisse de la place pour le geste prévu (mains, objet).

**Sur chaque clip** (extraire des images à 0 %, 25 %, 50 %, 75 % et 100 %, plus la transcription audio) :
1. Le sujet bouge jusqu'à la dernière image : pas de clip figé, pas de coupe non voulue en plan unique.
2. Le corps et le visage restent identiques entre la première et la dernière image : pas de gonflement, de rajeunissement ni de cheveux qui repoussent.
3. Le produit, l'étiquette, les écrans, cadres, horloges et calendriers restent identiques d'une image à l'autre, sans duplication.
4. Mêmes vérifications de comptage que pour l'image : personnes, mains, figurants qui entrent dans le champ.
5. Ni sous-titres ni texte ajouté. Aucune planche de référence visible.
6. Parole (transcription automatique comparée à la réplique) :
   - tous les mots sont présents, dernier mot compris, sans répétition ;
   - la durée respecte « before second N » ;
   - seul le bon perso parle, et la bouche est fermée après la réplique ;
   - la marque est prononcée « li-na-É » ;
   - l'accent est français de France : mesure automatique d'accent ou de langue si possible. Sinon, systématiser les formulations anti-québécoises en prévention.
   - La voix ne doit être ni plate ni trop jeune : utiliser des mesures (variance de hauteur et d'énergie).
7. Lip-sync (seedance) : décalage bouche/audio ; bouche fermée sur les silences ; pas de nez ni de traits ajoutés sur la mascotte.
8. Caméra : ni dézoom ni recadrage non demandé.
9. Statut nsfw/failed :
   - ne jamais relancer le même prompt plus de 2 fois ;
   - au 2e refus, reformuler la réplique (retirer ménopause/hormones, fusionner un CTA court avec l'offre) ou passer en muet + voix off ;
   - compter les refus dans le budget.
10. Plafond de reprises : 3 versions maximum par plan.
    - Au-delà, changer de stratégie plutôt que de relancer : simplifier l'action, découper en plan unique, changer de moteur selon (c), ou corriger le défaut local en edit vidéo.
    - Les données montrent que les plans qui ont fini par marcher sont passés par l'un de ces changements, pas par la 5e relance du même prompt.

**Ce que je n'ai pas pu observer** :
- quelle prise a été retenue au montage (aucun like ni statut de review) ;
- le choix entre les 3 options de perso et entre les 3 voix (le choix se déduit seulement de la version reprise ensuite) ;
- les vidéos elles-mêmes : seuls les prompts et les métadonnées ont été lus.
