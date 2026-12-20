# Contrôle automatique et reprises

L'IA ne voit ni n'entend une vidéo : elle **lit des planches d'images** (`scripts/planche.py`) avec son outil de lecture d'images, et **mesure le son** (`montage.py qa`, `voix.py`). Tout clip, toute image passe par ce contrôle **avant** d'être utilisé ; un défaut se refait avant la preview, jamais après.

Règle d'économie : on ne contrôle que **la partie du clip qui sera montée** (la durée du plan depuis le début utile, `head` déduit). Un défaut dans la seconde qui sera coupée n'est pas un défaut.

Si l'IA qui exécute le skill ne peut pas lire d'images : `video_analysis_create` de Higgsfield (`mode: precision`, après `media_upload` du clip) avec la liste de contrôle ci-dessous en `prompt` ; c'est payant, à compter dans le budget (`higgsfield=…`).

## 1. Défauts, du plus fréquent au plus rare (57 prods analysées)

| # | Défaut | Fréquence | Comment le voir |
|---|---|---|---|
| 1 | Texte, étiquette, écran qui **morphe**, ou texte parasite (sous-titres, logos, lettres sur les vêtements, enseignes) | ~80 % des prods | planche : comparer le texte aux images 0, 50 et 100 % ; aucun texte non prévu |
| 2 | **Flacon / objet** qui se duplique, tourne, change de main ou de taille, apparaît de nulle part, a l'air collé | ~70 % | planche : un seul flacon, plus petit que la main, étiquette face caméra, même place |
| 3 | **Corps / visage** qui dérive (air enceinte, ventre qui regonfle, visage qui rajeunit, bodybuilder, cheveux qui repoussent) | ~45 % | planche : comparer 0 % et 100 %, puis à la planche du perso |
| 4 | **Parole** : mots répétés ou ajoutés, dernier mot avalé, ligne trop longue, départ tardif, mauvais perso qui parle, bouche qui bouge après la réplique, accent québécois, « Lynaé » mal dit, voix plate ou trop jeune | toutes les prods parlées | `montage.py qa` (mots), `speech_bounds` (départ, fin), planche `--debut` et dernière image (bouches) |
| 5 | **Mains, doigts, nombre de personnes**, figurant qui entre | ~60 % | planche : compter |
| 6 | **Clip figé** ou fin morte | ~50 % | `montage.py qa` : `QUASI FIGÉ`, `se fige à la fin` |
| 7 | **Refus NSFW** (5 à 30 % des jobs selon les prods) | ~50 % | statut du job `nsfw` |
| 8 | **Planche de référence visible** (grille, fond gris) ou perso de la référence de style copié | ~25 % | planche : première image surtout |
| 9 | **Action** pas faite, trop tardive ou sans impact | ~25 % | planche : l'action est-elle visible dans la fenêtre du plan ? |
| 10 | **Caméra** qui zoome, dérive, coupe ou saute d'angle | ~15 % | planche : cadrage 0 % = 100 % sur un plan fixe |
| 11 | **Contamination** entre références (ethnie, accessoire, style imposé à tous) ; figurants non conformes | ~15 % | planche vs fiche de plan |
| 12 | Dérive en **multi-plans** (perso qui revient à l'état « avant ») | rare | planche du clip long |
| 13 | Physique fausse (seringue, liquide), cou qui grossit quand le ventre se vide | rare | planche |

## 2. Contrôle de chaque image (frame, rendu solo, vue, flacon)

Lire l'image (ou la planche `planche.py grille` du lot). Tout doit être vrai, sinon on refait **avant** d'animer :
1. Nombre de personnes, bras, mains (5 doigts), pieds = ce qui est prévu ; chaussures appariées.
2. Aucun texte non prévu ; texte prévu exact au caractère près (« COMPLEXE DRAINANT », « Lynae » sans accent sur le logo, chiffres).
3. Flacon : un seul, plus petit que la main, étiquette face caméra et lisible, même grain et mêmes ombres que la scène ; absent des plans où il n'a rien à faire.
4. Identité : visage, âge apparent, coiffure, tenue, corpulence = planche du perso ; état (avant / après) = celui du plan.
5. Style = bible ; aucun perso de la référence de style copié ; pas de planche ni de fond gris dans une frame.
6. Rien qui expose au filtre (section 5 de references/prompts.md).
7. Frame d'un plan parlé : bouche fermée, regard dans la bonne direction.
8. Plans qui doivent raccorder (rime, oui / non) : même cadrage, objets aux mêmes places, même orientation (pas de miroir).
9. Le cadre 9:16 laisse la place au geste prévu (mains, objet) ; pas de main ou de téléphone parasite.

## 3. Contrôle de chaque clip

À réception de chaque clip (`curl` dans `clips/{id}.mp4` dès qu'il sort, pendant que les autres tournent) :

**Mesures** (scripts) :
1. `python3 montage.py prod.json qa` : clip manquant, `QUASI FIGÉ` (mouvement < 1 ; faux positif possible sur une scène sombre : regarder la planche), `se fige à la fin` (le montage n'utilise que la partie animée ; défaut seulement si la partie animée est plus courte que le plan).
2. Plans parlés (après `montage.py prod.json transcribe`, qui transcrit les clips listés dans `lines` / `voice`) : `mots ≥ 0,8`, pas de `MOTS EN TROP / RÉPÉTÉS`, pas de `RÉPLIQUE ATTENDUE MAIS AUCUNE PAROLE`. Mot « Lynaé » présent dans la transcription quand il est dit (whisper l'écrit souvent « Linaé » : accepté ; « Lina et », « Lynn » : refaire).
3. Départ et fin de la parole (`speech_bounds`) : départ dans la première seconde, fin avant la seconde demandée. Parole détectée sur presque toute la durée alors que la réplique est courte : musique ou bruit continu → refaire avec `No music`.
4. Voix d'un même perso dans tous ses clips : `python3 voix.py clips --ref extraits/claire.mp3 clips/H1b.mp4 clips/V05.mp4 …` ; un clip signalé (écart > 2,5 demi-tons à la médiane, ou > 4 à l'extrait) est refait.

**Regard** (planche) : `python3 planche.py bandes --out qa clips/X.mp4` (5 images de 0 à 100 %) ; plans parlés : `--debut` en plus (4 images par seconde sur la première seconde et demie). Lire chaque bande et vérifier :
1. Identité constante et conforme à la planche (visage, cheveux, tenue, corps, état).
2. Comptes : personnes, mains, doigts ; aucun figurant qui entre.
3. Flacon : un seul, même taille, même main, étiquette identique de la première à la dernière image.
4. Texte : aucun non prévu ; le texte prévu ne change pas.
5. Décor = vue du lieu ; aucune planche, grille ou fond gris (surtout à la première image : sinon `head` au montage).
6. Caméra : pas de zoom ni de coupe non demandés.
7. Action : faite, visible, dans la fenêtre du plan, avec son impact.
8. Bouches : seul le perso qui parle bouge les lèvres ; bouches fermées sur un plan muet et après la réplique.
9. Style = bible (couleur, N&B, médium).
10. **Hook** : sans lire le texte ni entendre le son, comprend-on de quel problème il s'agit ? Sinon le plan est à refaire (geste univoque + objet marqueur), c'est le test qui compte le plus.

**Même perso, deux moteurs** : mettre côte à côte la bande d'un plan Happy Wan et celle d'un plan Muse du même perso ; un écart (visage, coiffure, tenue, proportions) se refait comme un défaut.

## 4. Verdict

| Verdict | Quand | Suite |
|---|---|---|
| **Retenu** | aucun défaut dans la partie montée | noté dans `plans[].prises` |
| **Retenu, corrigé au montage** | premières images parasites (`head`), fin figée hors de la fenêtre, plan un peu court (`fit`, ralenti ≤ 0,75×) | réglage dans `prod.json` |
| **À refaire** | tout défaut bloquant : identité, flacon, texte, mains visibles, parole fausse, mauvais perso qui parle, figé dans la fenêtre, planche visible, action ratée quand elle est le sujet du plan, hook illisible sans le son | échelle de reprises (§ 5) |
| **Accepté et signalé** | plafond de prises atteint ou budget épuisé, défaut mineur restant | meilleure prise gardée, ligne dans `a_verifier`, statut final `À VÉRIFIER` |

Les défauts corrigés ne sont pas racontés un par un : une ligne par plan refait dans le manifeste suffit.

## 5. Échelle de reprises

Avant chaque reprise : `python3 budget.py peut happy_wan=6` (ou le poste du plan). Code 3 = plus de budget : on accepte et on signale.

1. **Prise 1.** Une prise par plan ; **deux prises d'emblée** (`prises_risque`) sur les plans à risque : flacon en gros plan, texte à l'écran, révélation, concept clé d'un hook, action physique précise. Moins cher qu'une ronde de reprises.
2. **Reprise A : même moteur, consigne corrigée.** Jamais le même prompt : on ajoute le garde-fou précis du défaut constaté (references/prompts.md, section 4), on raccourcit, on précise le timecode de l'action.
3. **Reprise B : le même défaut revient → on change de méthode**, pas de relance à l'identique :

| Défaut qui revient | Changement |
|---|---|
| Décor ou perso qui dérive en références seules | frame de départ (Happy Wan : `start_image` seule ; Muse : `@Image1` + `opens exactly on @Image1`) |
| Texte ou étiquette qui morphe | caméra verrouillée, étiquette tournée (`label turned away`), ou frame de départ faite en `gpt_image_2_6` |
| Action ratée | un seul geste, timecode explicite, ou un plan court dédié à l'action seule |
| Flacon collé, mauvaise taille | changer la mise en scène : le flacon sort d'une poche ou d'un sac dans le clip, ou plan d'insert séparé |
| Parole fausse ou répétée (Muse) | réplique raccourcie (≤ 2,5 mots/s), ou coupée en deux clips |
| Mauvais perso qui parle | interlocuteur de dos en amorce floue, une seule bouche visible |
| Plan muet raté deux fois en Happy Wan | MAGI-2 (`magi_2`, 1080p, `Silent.`) |
| Dérive dans un clip multi-plans | un clip par plan |
| NSFW | table de la section 5 de references/prompts.md, puis plan muet + voix off ou autre mise en scène |

4. **Reprise C (dernier recours).** Corriger localement plutôt que tout refaire : Genjutsu Lite pour un objet ou un texte (`hf_mult_replace_object_flash`), Muse `video_edit` (non testé chez nous : `Keep every other pixel identical, change only …`) ; ou au montage, remplacer le plan par un autre plan validé du même passage ; ou supprimer un plan non indispensable (les voisins s'allongent).
5. **Plafond : 4 générations par plan muet, 5 par plan parlé** (première prise comprise), refus NSFW compris. Au-delà : meilleure prise gardée, signalée. Les prods passées le montrent : les plans qui ont fini par marcher sont passés par un changement de méthode, jamais par la 5e relance du même prompt.

## 6. Contrôle avant livraison

- `montage.py prod.json timeline V` pour chaque version : toutes les ancres trouvées, aucun plan de moins de 0,8 s.
- Previews (hooks à la suite, une version complète) : pas de carton gris (clip manquant), pas d'`ATTENTION … réplique coupée` ni de `NOTE … dernière image tenue` non voulus.
- `planche.py bandes --n 12` sur la preview complète : pas d'image flash aux coupes, sous-titres dans le cadre, cartouche du hook présent.
- Chaque version a la bonne durée (± 1 s de sa piste) et le bon hook.
- Après le rendu final : zip ≤ 380 Mio (sinon deux zips), noms de fichiers conformes au contrat.
