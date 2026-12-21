# Types de vidéos, découpage, branches

## 1. Reconnaître le type (sans demander)

Le moteur suit le plan : **quelqu'un parle à l'écran → Muse ; personne ne parle → Happy Wan**. Une même vidéo mélange souvent les deux.

| Type | Se reconnaît à | Audio au montage | Clips |
|---|---|---|---|
| `chanson` | pistes Suno jointes, paroles chantées dans le brief | la chanson de chaque version | muets Happy Wan ; Muse seulement pour un perso qui parle ou chante (§ 4.5) |
| `voix_off` | un narrateur raconte sur des images | voix off Flora, générée par le skill | muets Happy Wan |
| `persos` | persos stylisés (3D, pâte à modeler, cartoon…) qui disent des répliques, hors drama | répliques des clips (+ voix off éventuelle) | Muse pour les répliques, Happy Wan pour le reste |
| `drama` | des personnages se parlent à l'écran, ni voix off ni chanson | répliques des clips bout à bout | Muse, plans muets en Happy Wan |
| `realiste` | un humain réaliste parle à l'écran (UGC, témoignage, expert, Anne) | répliques des clips (+ voix off sur b-roll) | Muse pour les répliques, b-roll en Happy Wan |
| `mixte` | voix off **et** moments parlés à l'écran | voix off Flora + répliques insérées (`voice` en `insert`) | Muse pour les moments parlés, Happy Wan pour le reste |

Cas limites :
- Un brief « réaliste » avec beaucoup de texte : seules les phrases où voir la bouche compte (accroche, émotion, témoignage face caméra) sont en Muse ; le reste passe en **voix off de la même voix** sur des b-rolls Happy Wan. Plus de « double vidéo » (vidéo parlée en fond + b-roll par-dessus).
- Un enfant qui parle : risque NSFW élevé ; enfant muet + voix off de la même voix si possible.
- Type indécidable : prendre le plus probable, l'écrire dans `decisions` avec la raison.

## 2. Format

| Format | Se reconnaît à | Découpage |
|---|---|---|
| `hooks_body` (le plus courant) | 3 à 5 hooks + un body commun | un clip court par plan (3 à 6 s au montage) ; chaque version = hook n + body |
| `chanson_complete` | une seule chanson longue (2 à 4 min) à illustrer | un clip par moment clé, durée selon ce qui s'y passe (§ 4.4) |
| `simple` | une seule vidéo, sans hooks | comme `hooks_body` avec un seul « hook » vide |

## 3. Découpage et fiches de plans

1. **Chaque phrase du brief = au moins un plan.** Plans de 1 à 6 s au montage. Hooks : 2 à 3 plans chacun, **visuellement différents d'un hook à l'autre** (décor, lumière, échelle : deux hooks au même décor = à refaire).
2. **Un plan par moment clé**, jamais à intervalle fixe : une parole forte, un changement d'état, le produit, un écran, une action.
3. **La variété vient du cadre** : large, moyen, gros plan visage, insert d'objet, par-dessus l'épaule. Jamais deux plans voisins au même cadrage (doublon).
4. **Le test qui compte** : un spectateur qui scrolle sans le son comprend de quel problème on parle. Geste univoque que seul ce problème provoque + objet marqueur. Jamais d'anatomie interne réaliste ; une métaphore habitée (atelier dans la jambe, gouttes à cornes) reste lisible d'un coup d'œil.
5. **La rime** : plan du problème et plan de la reprise au même cadre, même axe, même lumière ; seule l'action change. Les deux en frame de départ, la seconde en éditant la première.
6. **Un seul état du perso par clip** (avant / pendant / après), avec sa tenue et ses références. Deux états dans un clip = le modèle revient au premier.
7. **Fiche par plan** (dans `plans[]` du manifeste) : id (`H1a`, `V02b`…), phrase, versions concernées, perso + état, lieu + vue, cadrage, mouvement de caméra, qui parle et avec quelle voix, moteur, références (@Image / @Audio), ancre audio (2 à 4 premiers mots qui ouvrent le plan), frame de départ oui / non, durée, risque (oui / non).

Durée demandée au moteur : durée du plan (version la plus longue) + 1 s ; **minimum 4 s en Muse, 3 s en Happy Wan** (on paie à la seconde). Le montage recoupe à l'image près.

## 4. Branches

### 4.1 Voix off (et vidéo mixte)

- Voix choisie pour le concept (qui raconte, âge, ton) par le choix automatique (references/casting-voix.md). Générée sur Flora d'une traite par version (hook + body), ×1,15 à ×1,17, blancs coupés.
- Vidéo mixte : la **même voix** sert à la voix off (Flora, mêmes réglages) et en `@Audio` des clips Muse. Au montage, chaque réplique est un plan listé dans `voice` en `insert` : la voix off s'arrête le temps de la réplique et reprend.
- Le découpage voix off / parlé à l'écran se décide phrase par phrase et s'écrit dans `decisions`.

### 4.2 Persos stylisés qui parlent

- Un clip par réplique (5 à 7 s ; au-delà de ~20 mots, deux clips). Toujours le nom du perso avant sa réplique (jamais « he says »), une seule bouche active.
- Réactions muettes, inserts, plans d'ambiance du même film : Happy Wan, mêmes références.
- Voix off éventuelle : Flora, posée au montage, jamais générée par Muse.

### 4.3 Drama

Objectif : on ressent l'émotion, les voix sont naturelles et identiques d'un clip à l'autre, rien n'est incohérent (bon perso qui parle, bon regard, même décor, même place).
1. **Décor jamais redessiné** : par lieu, trois vues vides 16:9 4k (face, côté A, côté B), faites une fois, passées en référence décor de chaque plan du lieu.
2. **Fiche de lieu** : la ligne entre les persos qui se parlent et le côté de cette ligne où reste la caméra (chacun garde son côté d'écran dans le champ et le contrechamp) ; une **phrase de lumière** par lieu et par moment, recopiée mot pour mot dans chaque prompt du lieu ; la place fixe de chaque perso et de chaque objet.
3. **Frame de départ** (si retenue) = un recadrage 9:16 d'une vue + les persos ajoutés ; changement de pose = édition de la frame précédente.
4. **Plans parlés à deux** : interlocuteur de dos en amorce floue ; troisième perso visible déclaré muet.
5. **Tenue et accessoires écrits dans chaque prompt** ; personne ne tient un objet déjà posé dans le décor.
6. **Une action clé se voit en entier** (l'objet tombe des mains jusqu'au sol) : frame de départ avec l'objet en main, prompt qui décrit la chute et l'impact.
7. **Fin de plan tenue, jamais figée** ; un son naturel nommé par clip, aucun bruitage ajouté.
8. Clips parlés de 5 s (`finished before the fourth second`), ou plus si la réplique l'exige ; clips muets 3 à 4 s.
9. Livraison : montage `dialogue` (clips bout à bout recoupés sur la parole, references/montage.md), sans texte incrusté sauf demande, plus les clips Higgsfield d'origine numérotés dans l'ordre.

### 4.4 Chanson

Objectif : un clip émouvant, en accord avec la musique, où tout reste cohérent (places, objets, décors) pendant que les angles varient souvent. Ce qui faisait refaire, par fréquence : l'état de l'héroïne (trop mince, trop exagérée, air enceinte, une autre femme), le flacon, les incohérences de scène (persos placés différemment d'un plan à l'autre), les images parasites, les pistes Suno coupées avant la fin.

1. **La piste d'abord** : `montage.py transcribe` dès réception, puis pour chaque version vérifier qu'elle va jusqu'au bout (dernière phrase du brief chantée : offre, bouton) et comparer les paroles chantées au brief. **Les visuels suivent ce qui est chanté** ; tout écart va dans `hypotheses`.
2. **La chanson n'est pas donnée au moteur vidéo** (sauf un perso qui chante, § 4.5) : le body est commun à plusieurs versions, le calage se fait au montage.
3. **Rôle par partie** : couplets = l'histoire, plans moyens ; refrain = l'émotion, gros plan visage ou plan large ; pont = le creux, un insert d'objet ; fin = reprise du plan d'ouverture, héroïne transformée (rime). Deux lumières qui portent l'arc : froide et plate avant, chaude et dorée après. Plans plus courts quand le tempo monte.
4. **États de l'héroïne** (avant, milieu, après) : trois planches tirées de la même image par retouche ; un tableau « quel état sur quel couplet » ; chaque clip ne reçoit que la planche de son état.
5. **Lieux** : vues vides + plan de placement (qui est à quelle table, de quel côté, ce qui est posé où), écrit dans chaque prompt du lieu ; un plan large de placement passé en référence.
6. **Clips, trois durées** : courts 3 à 5 s (émotion, inserts, flacon, écrans, état de l'héroïne) ; moyens 6 à 10 s (une action avec un début et une fin) ; longs 15 à 30 s seulement là où rien de précis ne doit se passer (ambiance, marche, danse), découpés en `Shot 1 (0-4s): …`.
7. Ordre de grandeur, chanson complète de 4 min : 30 à 35 clips, ≈ 260 s, ≈ 26 € en Happy Wan 720p.
8. Premières images des clips en références seules (décor vide, planche) : coupées d'office (`head`).

### 4.5 Perso qui parle ou chante sur une chanson

Seulement si ça sert le concept (le dire dans `decisions`). Clips Muse, mêmes références que ses plans muets.
- **Réplique par-dessus la chanson** : voix validée en `@Audio` ; au montage, plan dans `voice` en `duck` (la chanson baisse pendant la réplique).
- **Il chante une ligne** : le passage exact de la piste (≤ 30 s) en `@Audio` (references/prompts.md 3d) ; seulement dans un hook, ou dans le body si ces paroles sont identiques dans toutes les versions ; essai de 4 s d'abord.

### 4.6 Réaliste / UGC

On croit à une vraie personne filmée : gestes, mains, voix, cohérence d'un clip à l'autre.
1. Script découpé en répliques : une phrase ou une idée par clip, 5 à 7 s, 20 mots au plus.
2. La personne : portrait de référence (3 options si inventée, ses vraies photos si c'est une personne réelle comme Anne, sans options).
3. Références seules en UGC simple face caméra (portrait + décor) ; frame de départ quand le cadre, l'objet en main ou le décor exact comptent.
4. **Un geste par clip**, décrit du début à la fin. **Tenir et montrer plutôt que manipuler** (ouvrir le flacon, presser la pipette donnent des mains ratées : en faire un insert court séparé). Pas de contact entre deux personnes dans un plan parlé.
5. **Mains** entièrement dans le cadre ou entièrement hors cadre, jamais coupées au bord ; au repos ou tenant un seul objet.
6. Une seule bouche visible par clip.
7. Incrustation sur un b-roll ou une page : la personne sur fond vert uni, éclairage égal ; le détourage se fait hors skill (le signaler).

## 5. Frame de départ ou références seules (décision du skill)

Par défaut **références seules** (le moteur compose librement : ambiance, plans larges, mouvement, chanson, UGC face caméra simple). **Frame de départ** dès qu'un de ces cas s'applique au plan :
1. rime visuelle (avant / après au même cadre) ;
2. flacon en gros plan, étiquette qui doit rester lisible ;
3. texte à l'écran (écran, page produit, pancarte) ;
4. même place dans un même décor sur plusieurs plans (drama avec placement) ;
5. révélation, action précise à un endroit précis ;
6. plan qui a déjà raté deux fois en références seules (échelle de reprises).

Une frame de départ coûte une image (≈ 0,10 €) et un contrôle ; en Happy Wan, elle ne se combine avec aucune autre référence : elle doit déjà contenir les persos, le flacon et le décor justes. `options.frames` (`toujours` / `jamais`) prime sur cette règle.
