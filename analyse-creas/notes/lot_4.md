# Analyse créas — Lot 4 (14 projets Higgsfield)

Méthode : lecture seule via le MCP Higgsfield (get_project, list_project_assets, get_project_asset_summary, get_project_asset_prompt). Aucune génération ni modification.
- **Projets courts** (moins de 80 assets) : tous les prompts vidéo ont été lus.
- **Gros projets** : lecture par échantillon :
  - les premières et dernières pages de vidéos ;
  - tous les jobs NSFW ou failed lus ;
  - les relances isolées tardives, qui montrent la correction apportée ;
  - un échantillon d'images.
- **Limites rencontrées** (aucune erreur d'outil) :
  - Review/liked = `none` partout : on ne sait jamais quelle prise a été gardée.
  - get_project ne renvoie ni brief ni mémoire.
  - Pagination limitée à ~16 éléments par page.
- **Notation** :
  - **[obs]** = lu dans les prompts ou les métadonnées.
  - **[déd]** = déduit, par exemple le défaut corrigé, déduit de ce qui a été ajouté au prompt.

| Projet | Assets / vidéos | Moteurs vidéo | NSFW+failed |
|---|---|---|---|
| C-ANNE-ALERTE-FORMULATION | 66 / 46 | gemini_omni, happy_wan, kling4_0 | ~6 |
| C-LYMPHE-PICOLE | 133 / 66 | wan2_7 (×14), kling3_0 (~50) | qq |
| C182-FAUX-SITES | 101 / 60 | seedance_2_5 (100 %) | 1 |
| C-SERINGUE-ZONES-HAPPYWAN | 153 / 45 | happy_wan (100 %) | 0 vu |
| C-CAMION-PONT | 46 / 9 | seedance_2_5 (100 %) | 0 |
| C-RETENTION-CASQUETTE | 267 / 152 | gemini_omni (92), kling3_0 (60) | 13 |
| C-FOIE-USINE-CHANSON | 158 / 69 | magi_2 (100 %) | ≥2 |
| C-SAGE-NOTE-SUR-10-HOMME | 85 / 70 | gemini_omni (63), kling3_0 (~7) | qq |
| LYNAE-HOMME-PAPA-EXPLIQUE | 391 / 202 | gemini_omni (165), kling3_0 (~37) | 19 |
| C-LA-DEMI-COUPE | 440 / 181 | magi_2 (100 %) | qq |
| C-LOUP-COCHON-HOMME | 348 / 256 | gemini_omni (231), kling3_0 (~25) | **77 (30 %)** |
| C-VOISIN-62-ANS-HOMME | 146 / 65 | magi_2 (64), kling3_0 (1) | 3 |
| C180-FAUSSES-EXCUSES | 77 / 37 | kling3_0 (100 %) | 0 |
| C-ABRIBUS-NUIT | 16 / 8 | kling3_0 (4), seedance_2_5 (4) | 0 |

Toutes les images (frames de départ, character sheets, éditions) sont faites en **nano_banana_flash**.

---

## 1. C-ANNE-ALERTE-FORMULATION (13fec00f) — 2026-12-15
- **Type** [obs] : UGC réaliste face caméra. Anne, 55 ans, fondatrice, parle en FR natif.
- **Moteurs** [obs] :
  - gemini_omni pour les plans parlés ;
  - happy_wan pour le b-roll multi-shot de l'atelier (« Shot 1 (0-4s)… », refs numérotées : 1 = flacon, 2 = boîte, 3 = pièce) ;
  - kling4_0 ×3 pour les inserts produit muets.
- **Frames** [obs] : nano_banana_flash, par lots de 3 (options).
- **Structure du prompt parlé** [obs] : LOOK / PERSON / VOICE / ACTION / LINE / AUDIO, ouvert par « Use the image as the opening frame. In a single continuous shot, no scene cuts. »
- **Formules récurrentes** [obs] :
  - « Exactly two hands, five fingers each. »
  - « exactly once, with no repeated words, the whole line finished before second N »
  - « Everyday spoken French from France, standard Parisian accent, never Québécois. »
  - « The brand name Lynaé is pronounced li-na-é. »
- **Flacon** [obs] : « The bottle stays in her right hand the whole clip, never changes hands, never disappears, no second bottle appears; its label never changes. »
- **NSFW** [obs] : 5 NSFW sur deux répliques.
  - La menace « Remboursez-moi vite sinon je vais saisir soixante millions de consommateurs ». Correction [obs] : ligne coupée en 2 clips, ton « light, slightly amused », ajout de la glose « (the name of a well-known French consumer magazine) ».
  - La CTA « Alors cliquez tout de suite… ». Correction [obs] : également scindée.
- **Feuille lue à l'écran** [obs] : « the camera sees only the plain back of the sheet », pour éviter du texte illisible. Un NSFW faux positif sur ce plan.
- **Inserts kling4_0** [obs] : « the label text never changes, never morphs », « Constant movement from the first to the last frame ».
- **Retakes** [déd] : ~46 vidéos pour ~27 plans, soit ~1,5–2×. Lots de 12 en parallèle, puis relances ciblées.

## 2. C-LYMPHE-PICOLE (245ec1c3) — 2026-11-30
- **Type** [obs] : explicatif homme.
  - Un docteur cartoon 3D parle sur fond chroma vert, lip-sync sur un audio en **wan2_7** (×14).
  - B-roll grotesque 3D en **kling3_0** (~50) : homme visqueux, bière, lymphe bouchée.
- **Docteur** [obs] : « perfectly lip-synced to the audio: his mouth opens and closes on every syllable… The flat chroma-key green background stays perfectly uniform and unchanged. »
- **Bloc kling** [obs] : « Keep the character and framing exactly as the start image. Constant movement from first to last frame, never still… No music, no voice, no text. »
- **Corrections [obs] et défaut corrigé [déd]** :
  - « he always has exactly two arms » → bras en trop.
  - « his face stays the same yellow color » → dérive de couleur.
  - « his body shape stays exactly as in the start image » / « his flat belly stays flat » → morphing du corps.
  - « the blank red tag… no writing ever appears » / « unbranded cans… no logos » → texte ou logos parasites.
- **NSFW kling** [obs] :
  - « semi-transparent slim body… golden lymph tubes » est bloqué.
  - Remplacé par « Stylized 3D medical illustration… bright golden network of thin lines », sans corps.
- **Images** [obs] :
  - Décors vides d'abord (« No people… No text. »), puis composition « Same framing as image 2… the man from image 1 ».
  - Garde-fou : « gross but not bloody. No intestines, no stomach, no organs, no blood. »

## 3. C182-FAUX-SITES (3f730421) — 2026-12-11
- **Type** [obs] : mascotte flacon 3D cartoon qui parle, face à de faux flacons et faux sites. Une femme est le 2e personnage, muette.
- **Moteur** [obs] : 100 % seedance_2_5, lip-sync sur un audio de référence.
- **Bloc pivot** [obs] : « The bottle character speaks the reference audio exactly, word for word, in French, its mouth perfectly lip-synced… mouth closed when the audio is silent… The teal label never changes, never morphs. Only the reference audio voice, no other voice, no music. »
- **Personnage muet** [obs] : « The woman never speaks, her mouth stays closed. » [déd] Sans cette phrase, le mauvais personnage parle.
- **Correction 08:23** :
  - Ajout [obs] : « Its mouth always stays the same dark brown cartoon mouth painted on the amber glass… never green, never coloured lips. »
  - Défaut [déd] : la bouche de la mascotte changeait de couleur.
- **CTA** [obs] : « gestures toward the bottom of the screen with its white-gloved index finger, like showing a button below the video ».
- **Données inexploitables** [obs] : ~17 vidéos ont le prompt stocké « final ». 1 NSFW.
- **Rythme** [obs] : lots de 10–16, puis relances à l'unité.

## 4. C-SERINGUE-ZONES-HAPPYWAN (53ee889b) — 2026-12-14
- **Type** [obs] : mixed media en plongée. Dessin au crayon et vraies mains : une vraie seringue aspire l'« eau » bleue des zones dessinées. Muet.
- **Moteur** [obs] : 100 % happy_wan.
- **Ouverture** [obs] : « Locked-off top-down camera over a pencil drawing on paper; the paper never moves. »
- **Textes manuscrits** [obs] : cités entre guillemets, avec « "AVANT : eau"… stay unchanged, letters never change. »
- **Plan seringue-ventre : ≥6 versions** [obs], la plus longue chaîne de corrections du lot :
  - v1 : simple « pull the plunger back ».
  - v2 : « Realistic syringe mechanics… filling only the space between the needle and the black stopper… behind the stopper the barrel stays clear ». [déd] La physique était fausse.
  - v3 : « use the syringe like a real one », « no longer hangs over the belt ». [déd] Le ventre ne dégonflait pas assez.
  - v4–v5 : « The neck stays exactly as it is, never growing ». [déd] Effet de bord : le cou grossissait.
- **Flacon** [obs] : « never rotates, never tilts, never changes shape, size, colours or label text; fingers never cover the label. »

## 5. C-CAMION-PONT (5ce51094) — 2026-12-06
- **Type** [obs] : faux UGC viral filmé au téléphone. Un camion percute un pont, le carton Lynae est éclaté, puis démonstration du flacon.
- **Moteur** [obs] : 100 % seedance_2_5.
- **Copie d'une vidéo de référence** [obs] : « The reference video gives the exact camera movement… ».
  - Beats timecodés « 0 to 2.5 s: … ».
  - Frames de début et de fin.
  - Images de référence nommées : flacon face/dos, boîte, « impact reference ».
- **Plan crash, v1 → v2** :
  - Ajout [obs] : « one single continuous take with absolutely no cut and no change of camera angle… The camera never jumps; it only moves the way a hand moves ».
  - Défaut [déd] : coupe ou saut d'angle.
- **Plan de 20 s / 6 beats** :
  - Découpé [obs] en 3 clips de 3–4 s.
  - Ajouts [obs] : « Exactly one bottle stays in her hand… Nothing disappears », « it never rises toward the road », « Bottle smaller than her hand ».
- **Cohérence entre plans** [obs] :
  - Boîte décrite texte par texte : « teal, Lynae logo, COMPLEXE DRAINANT… no icons on the front ».
  - Identité des mains POV : « short nude nails, thin gold wedding ring, thin silver watch ».
- **Retakes** [déd] : 9 générations pour ~4–5 plans, soit ~2×.

## 6. C-RETENTION-CASQUETTE (73d5ffe2) — 2026-12-02
- **Type** [obs] : UGC réaliste. Un homme de 55 ans (casquette marine) parle en cuisine et désigne les zones de rétention d'eau sur sa femme. B-roll kling3_0.
- **Casting voix** [obs] : la même réplique lancée ×3 avec 3 VOICE différents.
  - Seule voix réutilisée ensuite : « deep, calm, warm voice, unhurried, like a wise uncle ».
  - [déd] Choix humain à l'oreille.
- **NSFW gemini** (10) [obs] : quand il pointe le corps de sa femme (cuisse, hanche, jean).
  - Ajouts essayés : « A friendly wholesome health tip video », « without touching », « Her head stays out of frame ». Ils ne suffisent pas toujours.
  - Ce qui passe [obs] : zones neutres (joue gonflée, épaule).
- **Face swap** par édition vidéo [obs] : NSFW. Ajout ailleurs : « His face stays exactly as in the opening frame. » [déd] Dérive du visage.
- **kling b-roll** [obs] : « Exactly two hands in the whole video, both attached to the two sleeves, five fingers each; no other hand ever appears. » [déd] Main fantôme.
- **NSFW kling** ×3 [obs] : « 3D medical hologram… water trapped in the belly, hips and thighs », un corps féminin translucide.
- **Retakes** [déd] : 152 vidéos pour ~35 plans, soit ~4×.

## 7. C-FOIE-USINE-CHANSON (941adc68) — 2026-12-01
- **Type** [obs] : clip sur chanson, muet (musique en post). Cartoon rubber-hose années 1930 en N&B.
- **Moteur** [obs] : 100 % magi_2.
- **Bloc** [obs] : « Vintage 1930s black-and-white rubber-hose cartoon animation, ink lines, film grain. Keep the drawing, the man and framing exactly as the start image… Silent. No subtitles, no added text. »
- **Personnages en trop, v1 → v2** :
  - v1 [obs] : « Slow push-in… The three pot-bellied old men sway ».
  - v2 [obs] : « Locked static camera, no zoom, no pan… Exactly three men, the same three, stay in place the whole time; nobody else ever appears. »
  - Défaut [déd] : le push-in ajoutait des personnages.
- **Couleur parasite** [obs] : ajout de « pure black and white grayscale ink only, no colour at all ».
- **NSFW (torse masculin)** :
  - Bloqués [obs] : « squeezes his soft chest and it jiggles ».
  - Correction [obs] : « taps the front of his shirt… the shirt front wobbles like jelly with cartoon wobble lines ». L'effet passe sur le vêtement.
- **Retakes** [déd] : 69 vidéos pour ~25–30 plans, soit ~2,5×.

## 8. C-SAGE-NOTE-SUR-10-HOMME (a2a8b27f) — 2026-11-30
- **Type** [obs] : UGC réaliste. YEYE, 80 ans, sage chinois, note des plantes sur 10. LUI, hors champ, filme et pose les questions.
- **Deux voix dans un seul clip gemini** [obs] :
  - « SEQUENCE: First, YEYE listens… while LUI asks from behind the camera… Then YEYE answers ».
  - « Only these two lines are spoken, one voice at a time. »
- **Recasting de la voix hors champ** [obs] : « medium-low, plain, friendly » → « a low, plain natural speaking voice, slightly tired ».
- **Mauvais personnage qui parle** :
  - v1 [obs] : « not even « oui »; his lips stay closed ».
  - v2 [obs] : « He is the one LISTENING, not the one speaking… his lips never move » + « His voice is close to the microphone, behind the camera ».
- **Autres ajouts** [obs] : « The image stays clean: no letters or words ever appear on screen » ; « with no repeated or added words ».
- **Produits** [obs] : « at their true small size, both shorter than his hands… fronts facing the camera… no other object ever appears ».
  - kling : « Only the dropper is visible, never a bottle. »
- **Retakes** [déd] : 70 vidéos pour ~15–18 plans, soit ~4×.

## 9. LYNAE-HOMME-PAPA-EXPLIQUE (af7b4c6b) — 2026-12-01
- **Type** [obs] : sitcom familiale réaliste (PAPA, MAMAN, FILS de 7 ans). Une réplique = un clip.
- **Moteurs** [obs] : gemini_omni ×165, plus kling3_0 ×~37 pour les rendus 3D de lymphe.
- **Blocs** [obs] :
  - « CAST: … Only X speaks; anyone else visible keeps their mouth closed and only reacts. »
  - EYELINES / <NOM> VOICE / SHOT.
- **Caméra et positions, v1 → v2** :
  - v1 [obs] : « gentle handheld camera ».
  - v2 [obs] : « One single continuous static shot: the camera does not move, the framing never changes, the two people keep exactly their positions… Only these two people in frame. »
- **Mots en trop** [obs] : « says exactly these five words, nothing before and nothing after ».
- **Dernier mot mangé par le rire** [déd]. Correction [obs] : « pronouncing every word clearly, including the last word 'gratte-fesses' in full… Only after the last word, he giggles ».
- **Propriété intellectuelle** [obs] : « Spider-Man costume » utilisé une fois, sinon « red superhero costume ».
- **NSFW** :
  - Enfant + ventre de maman [obs] : réplique scindée ; « De quoi ? » passe seul, la partie ventre reste bloquée.
  - kling « transparent body » [obs] → « Macro scientific 3D render… lymph vessels », sans corps.
- **Retakes** [déd] : 202 vidéos pour ~45 plans, soit ~4–5×. 19 NSFW/failed.

## 10. C-LA-DEMI-COUPE (b8bf3fc2) — 2026-12-01
- **Type** [obs] : drame 3D « film d'animation » muet (VO et musique en post). Remake d'une vidéo gagnante.
- **Volumes** [obs] : 100 % magi_2 ; ~259 images.
- **Character sheets** [obs] : « Three views side by side: full body front view, full body three-quarter view, close-up of his face… Feet in frame. Flat neutral grey studio background. No text, no labels. »
- **Variantes de personnages** [obs] : « Edit image 1, keep the exact same man… Change only: ».
- **Frames réécrites depuis les frames de la vidéo de référence** [obs] :
  - « Erase completely every subtitle and caption word printed on the image. Change the people… so the frame shows exactly this: »
  - « Exactly two arms and two hands per person. »
  - « The woman keeps natural modest proportions. »
  - « No bottle, no flask, no dropper anywhere in the frame. » [déd] Le produit s'invitait.
- **Bloc vidéo v1 générique** [obs] : « Keep the characters, faces, clothes, setting, framing and 3D render exactly as the start image… never frozen… the image never shows words ».
- **Relances v2** [obs] : elles nomment chaque élément à garder :
  - « the blue France jersey » ;
  - l'écran du téléphone, avec « The text on the screen never changes, never morphs » ;
  - « No people. » pour les plans de voiture.
- **Retakes** [déd] : 181 vidéos pour ~45 plans, soit ~4×.

## 11. C-LOUP-COCHON-HOMME (da26a5d1) — 2026-12-09
- **Type** [obs] : fable illustrée parlante. Le loup (costume sombre) et le cochon (chapeau melon) discutent au café ; scènes muettes avec l'épouse et le cochon en pyjama.
- **Moteurs** [obs] : gemini_omni ×231, kling3_0 ×~25.
- **Style** [obs] : « Retro animated storybook illustration, inked lines and cross-hatching, sepia palette, paper grain ».
- **Voix** [obs] : « WOLF sounds like an ordinary sixty-year-old French man, not an actor and not a voice-over… Recorded live in the room with natural room acoustics. »
- **77 NSFW/failed sur 256 (30 %)**, record du lot [obs] :
  - NSFW 2× : « Et si j'te disais que ton bide à bière, c'est pas que du gras ? »
  - Puis répliques micro-découpées : « Pas le pain. » (NSFW), « C'est pour ça. » (NSFW), « Pas la bière. » (OK).
  - [déd] Le filtre se déclenche même sur des phrases anodines. La cause est probablement l'image ou le plan du loup, ou le hasard.
  - Contournement [obs] : relances multiples en parallèle, voix rajeunie (60 → 50 → 40 ans), ajout de « cartoon wolf ».
- **Évolution vers des prompts courts en 2-shot** [obs] : « the friend in the bowler hat on the left keeps his lips pressed shut and stays still, only blinking ». [déd] L'écouteur se mettait à parler.
- **kling muet** [obs] : « Only two characters… both stay in place the whole time. Both mouths stay firmly closed, nobody talks. Nothing else moves or appears. Silent. No text. »
- **Plans du loup en kling** [déd] : il existe des plans muets du loup en kling (« knowing smile… hands resting on the table »). Ils servaient probablement de secours aux plans gemini bloqués (non prouvé).

## 12. C-VOISIN-62-ANS-HOMME (e83cd610) — 2026-12-01
- **Type** [obs] : drame 3D « family film » en **voix off** (aucun clip parlant). Patrick, 62 ans, ventru : barbecue, fête de rue, naturopathe.
- **Moteurs** [obs] : magi_2 ×64, kling3_0 ×1.
- **Bloc magi** [obs] : « Keep the characters, faces, clothes, setting and framing exactly as the start image. Constant natural movement from the first to the last frame, never still. One single continuous shot, no cuts. Camera: … Action: … Sound: natural ambient sound only…; no voices, no speech, no music. No subtitles, no added text. »
- **3 NSFW sur 3, tous sur un torse d'homme** [obs] : « shirtless, he turns sausages », « shirtless, he waves his t-shirt », « he jiggles his soft chest under the polo ».
  - Correction [obs] : « shirtless » retiré → « the cheerful grandfather waves his grey t-shirt in the air like a victory flag ».
  - Le même plan est aussi doublé en kling3_0 « Silent ».
- **Images** [obs] :
  - Références numérotées : « Img1 = the scene to keep… Img2 = the exact Lynae bottle and its label ».
  - Étiquette décrite : « teal label, Lynae logo, big white words COMPLEXE DRAINANT, beige band… black rubber dropper bulb… No other text ».
  - Édition ciblée : « Keep image 1 exactly… Only change: … The only text in the image is XXL. »
- **Produit en vidéo** [obs] : « label facing camera, the label text never changes, never morphs, never blurs ».
- **Retakes** [déd] : ~1,5–2×.

## 13. C180-FAUSSES-EXCUSES (f0a7512b) — 2026-12-11
- **Type** [obs] : b-roll photoréaliste muet sous voix off.
- **Moteur** [obs] : 100 % kling3_0, 0 NSFW.
- **Images** [obs] : « Photorealistic stock b-roll photograph, natural light, realistic textures and contact shadows, strong dynamic composition. Vertical 9:16. No captions, no subtitles, no watermark, no added text. »
- **Bloc kling** [obs] : « Photorealistic live-action footage. Keep the people, objects, setting and framing exactly as the start image. Constant natural movement from the first to the last frame, never still. [caméra]. [action]. Silent. No subtitles, no added text. »
- **Corrections de la 2e vague** :
  - Mains + flacon « excuses » :
    - v1 [obs] : « Very slow push-in… Face stays out of frame ».
    - v2 [obs] : « Locked-off static camera, the framing never changes, the face never enters the frame: only the neck, chest and hands are visible ».
    - [déd] Le push-in faisait entrer le visage.
  - Camionnette :
    - Ajout [obs] : « All parcels stay plain brown cardboard with no writing, no words, no printed letters ».
    - [déd] Texte parasite sur les colis.
  - Autres ajouts [obs] : « The bottle label stays exactly the same, never changes, never morphs. » ; « The wall clock stays still. »
- **Retakes** [déd] : ~2,5×.

## 14. C-ABRIBUS-NUIT (fcbf2ba3) — 2026-12-06
- **Type** [obs] : faux UGC « OOH ». Une femme filme à l'iPhone, la nuit, l'écran pub d'un abribus qui affiche l'annonce Lynae.
- **Volumes** [obs] : 8 vidéos (kling3_0 ×4, seedance_2_5 ×4), 0 NSFW.
- **Retouche d'image, v1 → v2** :
  - v1 [obs] : « Only add these details… ».
  - v2 [obs] : « Do not move the camera, do not zoom… screen at exactly the same size and place, its whole frame and four corners fully visible and unobstructed… behind the glass, never in front of the screen ».
  - [déd] L'édition zoomait ou masquait l'écran.
- **Rendu photo** [obs] : « Real handheld phone photo, natural night noise, no filter, no cinematic grading ».
- **kling** [obs] :
  - « small breathing sway… never still, never a tripod. The advert on the screen stays exactly the same… text never morphs… Nobody enters the frame. »
  - Main : « exactly one hand, a woman's hand with nude nails, a thin gold wedding ring… ».
- **seedance v1 → v2** :
  - v1 [obs] : 20 s, 5 beats timecodés, pub animée, un passant.
  - v2 [obs] : 6 s, **first frame + last frame** imposées, refs numérotées (layout = image 3, flacon = image 4). Ajout : « the number "4312" appears at once as a whole word, always exactly 4312, it never rolls or changes ». Passant supprimé.
  - [déd] Le chiffre défilait ou se déformait.

---

# SYNTHÈSE DU LOT 4

## (a) Défauts les plus fréquents, classés, avec la correction qui a marché

| # | Défaut [déd à partir des ajouts] | Projets concernés | Correction qui a marché [obs] |
|---|---|---|---|
| 1 | **Blocage NSFW** (5 à 30 % des jobs) | ANNE, LYMPHE, RETENTION, FOIE, PAPA, LOUP, VOISIN, DEMI-COUPE | Voir le tableau de corrections NSFW juste après. |
| 2 | **Texte qui morphe ou texte parasite** à l'écran (étiquette, carton, écran de téléphone, chiffres) | 12 / 14 | « the label text never changes, never morphs » ; « no letters or words ever appear on screen » ; « All parcels stay plain brown cardboard with no writing… » ; chiffre « appears at once as a whole word… never rolls or changes » ; en image : « Erase completely every subtitle and caption word ». |
| 3 | **Le mauvais personnage parle** (l'écouteur bouge les lèvres) | C182, SAGE, PAPA, LOUP | « Only X speaks; anyone else visible keeps their mouth closed and only reacts » ; « He is the one LISTENING, not the one speaking » ; « keeps his lips pressed shut… only blinking » ; « The woman never speaks, her mouth stays closed ». |
| 4 | **Caméra** : coupe, saut d'angle ou push-in qui recadre, ajoute des gens ou fait entrer un visage | CAMION, FOIE, PAPA, C180, ABRIBUS | « One single continuous shot, no cuts » ; « Locked static camera, no zoom, no pan » ; « The camera never jumps; it only moves the way a hand moves » ; « nobody else ever appears / Only these two people in frame ». |
| 5 | **Membres en trop**, main fantôme | ANNE, LYMPHE, RETENTION, DEMI-COUPE, ABRIBUS | « Exactly two hands, five fingers each » ; « both attached to the two sleeves… no other hand ever appears » ; « exactly one hand ». |
| 6 | **Objet qui disparaît, se duplique ou change d'échelle** (flacon) | ANNE, CAMION, SAGE, SERINGUE | « never changes hands, never disappears, no second bottle appears » ; « Bottle smaller than her hand » ; « at their true small size, both shorter than his hands ». |
| 7 | **Diction** : mots répétés ou ajoutés, dernier mot coupé, ligne trop longue | ANNE, SAGE, PAPA, RETENTION, LOUP | « exactly once, with no repeated words, finished before the fourth second » ; « exactly these five words, nothing before and nothing after » ; « including the last word '…' in full… Only after the last word, he giggles » ; découper la ligne en 2 clips. |
| 8 | **Dérive de style, couleur ou identité** | LYMPHE, C182, FOIE, RETENTION | Nommer l'attribut et l'interdit : « his face stays the same yellow color » ; « never green, never coloured lips » ; « pure black and white… no colour at all » ; « His face stays exactly as in the opening frame ». |
| 9 | **Morphing du corps** ou effet de bord (le cou grossit quand le ventre se vide) | LYMPHE, SERINGUE | « his body shape stays exactly as in the start image » ; « The neck stays exactly as it is, never growing ». |
| 10 | **Plan long multi-beats raté** (20 s, 5–6 actions) | CAMION, ABRIBUS | Le découper en clips de 3–6 s, avec first frame et last frame imposées. |
| 11 | **Physique fausse** (seringue) | SERINGUE | Décrire le mécanisme réel pas à pas : « filling only the space between the needle and the black stopper ». |
| 12 | **Produit qui s'invite dans une frame** où il ne doit pas être | DEMI-COUPE, SAGE | « No bottle, no flask, no dropper anywhere in the frame » ; « Only the dropper is visible, never a bottle ». |

**Corrections du défaut n°1 (NSFW), selon le déclencheur :**

| Déclencheur NSFW [obs] | Correction qui a marché [obs] |
|---|---|
| Corps féminin pointé | Pointer une zone neutre (joue, épaule). |
| Corps translucide ou hologramme | Le remplacer par un « network of thin lines » ou une « Macro… vessels », sans corps. |
| Torse d'homme (« shirtless », « soft chest jiggles ») | Déplacer l'effet sur le vêtement (« shirt front wobbles ») ; supprimer « shirtless ». |
| Menace ou nom d'organisme | Couper la ligne, adoucir le ton, ajouter une glose entre parenthèses. |
| Enfant + corps d'un adulte | Scinder la réplique ; réattribuer la partie sensible. |
| NSFW aléatoire (LOUP) | Relancer en parallèle et varier la description de la voix. |

## (b) Formulations gagnantes à réutiliser telles quelles

**Ouverture de tout clip (image → vidéo)**
- « Use the image as the opening frame. In a single continuous shot, no scene cuts. »
- « Keep the characters, faces, clothes, setting, framing and [style] exactly as the start image. »
- « Constant natural movement from the first to the last frame, never still / never frozen: breathing, blinking, small gestures. »
- Fermeture : « Silent. No subtitles, no added text. », ou en version parlée « No music. No subtitles, no on-screen text, no captions. »

**Plan parlé (gemini_omni)**
- Blocs : CAST / EYELINES / <NOM> VOICE / SHOT / AUDIO.
- « Only X speaks; anyone else visible keeps their mouth closed and only reacts. »
- « says in everyday spoken French from France, exactly once, with no repeated words, finished before the fourth second: « … » »
- « standard Parisian accent, never Québécois. »
- « The brand name Lynaé is pronounced li-na-é. »
- Voix : « sounds like an ordinary [âge]-year-old French man, not an actor and not a voice-over… Recorded live in the room with natural room acoustics. »
- Après la ligne : « After the line he keeps his look, breathing, eyes alive, until the last frame. »
- « AUDIO: Only this line is spoken, once. »
- Deux voix dans un clip : « SEQUENCE: First… Then… Only these two lines are spoken, one voice at a time. »

**Lip-sync sur audio (seedance / wan)**
- « speaks the reference audio exactly, word for word, in French, its mouth perfectly lip-synced to the audio from the first to the last syllable, mouth closed when the audio is silent. Only the reference audio voice, no other voice, no music. »
- « The flat chroma-key green background stays perfectly uniform and unchanged. »

**Produit**
- « label facing the camera, the label text never changes, never morphs, never blurs »
- « The bottle stays in [her right hand] the whole clip, never changes hands, never disappears, no second bottle appears »
- « at its true small size, shorter than his hand »
- « fingers never cover the label »
- Étiquette décrite mot à mot : « teal label, Lynae logo, big white words COMPLEXE DRAINANT, beige band at the bottom, black rubber dropper bulb ».

**Anatomie et cadre**
- « Exactly two hands, five fingers each. »
- « Exactly two hands in the whole video, both attached to the two sleeves; no other hand ever appears. »
- « Locked static camera, no zoom, no pan: the framing stays exactly as the start image. Exactly N people, the same N, stay in place the whole time; nobody else ever appears. »
- « The image stays clean: no letters or words ever appear on screen. »

**Images (nano_banana_flash)**
- Références numérotées : « Img1 = the scene to keep… Img2 = the exact Lynae bottle and its label ».
- Édition : « Edit image 1… Keep absolutely everything identical… Only change: … »
- « Do not move the camera, do not zoom. »
- Character sheet : « Three views side by side… Feet in frame. Flat neutral grey studio background. No text, no labels. »
- Fermeture : « Vertical 9:16. No captions, no subtitles, no watermark, no added text. »

## (c) Ce qui a causé les changements de moteur

**Routage observé** : le moteur est choisi par type de plan, jamais au hasard.

| Type de plan | Moteur utilisé [obs] |
|---|---|
| Plan où quelqu'un parle en FR, son natif | gemini_omni_flash_1_2 |
| Lip-sync sur un audio imposé (mascotte, voix de référence, fond vert à incruster) | seedance_2_5 ou wan2_7 |
| Muet réaliste : b-roll, inserts, mains | kling3_0 / kling4_0 |
| Muet stylisé 3D ou cartoon (clip chanson, drama en voix off) | magi_2 |
| Mixed media en plongée, multi-shot | happy_wan |

**Bascules à l'intérieur d'un projet :**
1. **NSFW persistant** : le même plan est doublé dans un autre moteur. VOISIN : magi bloqué → kling3_0 « Silent ». LOUP : plans muets en kling probablement en secours de gemini [déd].
2. **Plan à prendre en muet** (insert produit, réaction sans parole) : on quitte gemini pour kling, ce qui supprime le risque de paroles parasites (ANNE, SAGE, PAPA).
3. **Plan long chorégraphié** : seedance avec vidéo de référence ou first/last frame plutôt que kling (CAMION, ABRIBUS) ; kling reste pour les variantes simples.
4. **Voix imposée ou constante** entre plans : seedance ou wan avec audio de référence plutôt que gemini, qui réinvente la voix à chaque clip (C182, LYMPHE) [déd].

## (d) Ce qu'une IA autonome doit vérifier elle-même sur chaque image ou clip

**Vérifier sur les images**
1. Le texte est exact, sinon refaire : nom Lynae, COMPLEXE DRAINANT, prix, chiffres. Aucun texte parasite : sous-titres, logos, écriture sur les cartons.
2. Les corps sont corrects : nombre de bras, mains et doigts, aucune main fantôme ; proportions « modest » pour les femmes.
3. Le flacon est conforme : étiquette face caméra, taille réelle (plus petit que la main), un seul flacon sauf si prévu. Aucun produit dans les frames où il est interdit.
4. Le cadrage est conservé après une édition : pas de zoom, l'élément clé n'est pas masqué (les 4 coins de l'écran sont visibles).

**Vérifier sur chaque clip (comparer les frames 0, 25, 50, 75 et 100 %)**
5. Identité stable : visage, couleur de peau, tenue, style (N&B, sépia) et forme du corps identiques à la start frame.
6. Plan continu : pas de coupe, pas de saut d'angle, aucun personnage qui entre ou disparaît, le nombre de personnes est constant.
7. Objets stables : l'étiquette ne morphe pas, aucun objet ne disparaît ou ne se duplique, les chiffres ne défilent pas.
8. Mouvement présent jusqu'à la dernière frame : pas de freeze.

**Vérifier le son des plans parlés (transcription ASR)**
9. Texte transcrit identique à la ligne, mot pour mot : pas de mot ajouté ou répété, dernier mot complet.
10. Bonne personne qui parle : un seul locuteur et les lèvres de l'écouteur immobiles.
11. Accent et langue : FR de France, pas québécois ; « Lynaé » prononcé li-na-é.
12. Pas de musique ni de seconde voix.

**Gérer les statuts NSFW et failed**
13. Lire le statut avant tout : `nsfw` ou `failed` → appliquer la table de contournement de la section (a), sans relancer à l'identique plus de 2 fois.
14. Si NSFW au-delà du seuil, prévoir une sortie : reformuler, puis scinder la réplique, puis changer de moteur (version muette + VO).

**Budget** [déd]
15. Ratio observé : 1,5 à 5 générations par plan conservé.
    - Lancer 1 prise par plan en lot parallèle.
    - Ne relancer que les plans en échec, avec le prompt corrigé (ajout ciblé d'une contrainte nommée), comme le faisait la prod humaine.
