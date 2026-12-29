# Marque : Lynaé

Fiche de marque lue à l'étape 0. Une autre marque = une autre fiche de la même forme (`marque-{nom}.md`), choisie par le champ `marque` du brief. Ce qui est noté ici prime sur les défauts du skill ; le brief prime sur ce qui est noté ici.

## Cible et ton

- Femmes de **52 ans et plus**, françaises. Elles doivent pouvoir se dire « c'est moi » ou « c'est ma voisine » : ordinaires, chaleureuses, jamais mannequins.
- Produit phare : **Complexe Drainant** (rétention d'eau, jambes lourdes, ventre gonflé, lymphe ; « 3 plantes », jamais « 4 »).
- Le texte vient du brief, **mot pour mot** : le skill n'ajoute aucune promesse ni allégation.
- Prononciation : « Lynaé » se dit **« li-na-É »** ; écrire « Lynaé » dans tout texte dit, « Lynae » (sans accent) sur le logo de l'étiquette.

## Le produit à l'image

- **Flacon** : verre ambré forme Boston ronde, bouchon strié, **poire noire en caoutchouc**, tube en verre court, liquide couleur miel. Étiquette **teal**, logo Lynae, grands mots blancs **« COMPLEXE DRAINANT »**, bande beige en bas. 60 mL, **≈ 11 cm pipette comprise : plus petit qu'une main**.
- Éléments Higgsfield (workspace Lynaé `e2fd2f9c-b078-4d91-9427-38282ad27b1b`) :
  - flacon nouvelle formule `LYNAE-Complexe-Drainant` : élément `118bae45-d882-4866-b9ed-8e4a14a1ed01`, photo de face : media `871186a4-8bc8-4269-8602-93aba93f5b89` ;
  - page produit validée `COUL-PageProduit` : élément `f79aa17f-c7f1-43b8-b299-8cbd9e331b91`, media `b66c7ee6-42a5-4c1c-b524-e9056fb5a7e8`. La page n'est pas en ligne : on l'adapte au style du concept, jamais une page inventée, jamais trop réaliste dans un concept cartoon ;
  - élément produit vu dans des prods plus anciennes : `55e5d7da-c9a5-4b73-a07a-b4582a2fa9a2` (vérifier avec `elements_get` avant usage : ancienne formule possible).
- **Flacons déjà stylisés** (à réutiliser tels quels si le style correspond) :
  - noir et blanc années 30 : job `e45f3d36-0d7f-45ed-a93b-28117229a96f`.
  - Chaque nouveau flacon stylisé retenu s'ajoute au champ de contexte (style → job id) et au journal du manifeste.
- Le flacon n'est **jamais** modifié dans une traduction.

## Casting (règles de Victor)

- Héroïne : femme de 52 ans et plus **qui fait son âge** ; gonflée quand le concept le demande, mais **jamais enceinte ni obèse**.
- **Casting blanc français** (`All characters are white French people` dans les prompts de figurants) ; figurants ordinaires, ne ressemblant à aucune célébrité.
- Jamais un perso d'une autre prod (sauf reprise voulue : mode `hooks`, suite).
- Style de la source ou des exemples copié vraiment (planche de la source en référence).
- Personne réelle : **Anne** (ses vraies photos en référence, ses lunettes noires, pas d'options).

## Voix validées

| Profil | Voix | Où | Notes |
|---|---|---|---|
| Femme 50-60 ans, narratrice chaleureuse ; voix d'Anne | **Ingrid**, Eleven v4, `voice_id FFXYdAYPzn8Tw8KiHZqg`, `stability 0,4` | Flora ; media Higgsfield `87e11e14-20be-4119-b75c-0726b009c9a7` (extrait de 14 s, validé dans Muse le 20/12) | 200 Hz, 6,6 demi-tons d'expressivité ; première de `voix.py` sur le profil femme:55 |
| Italien, femme, pub | **Aida** `QttbagfgqUCm9K0VgUyT` | Flora (ElevenLabs v3) | |
| Repères Gemini fr-FR | F : Gacrux (174 Hz, 0,93 sur femme:55), Sulafat (225 Hz, 0,82), Kore, Aoede, Leda ; H : Charon, Algieba, Iapetus, Orus | Flora `t2a-gemini-3-1-flash-tts` | à proposer quand la bibliothèque n'a rien pour le profil |

Descriptions validées par Victor (repères pour décrire une voix à proposer) :
- femme d'une petite cinquantaine : alto chaude et basse, un peu voilée, douce et posée, maternelle, jamais aiguë ni juvénile ;
- homme de cinquante ans : voix naturelle et basse, un peu enrouée, gorge sèche, rythme irrégulier, petites respirations, diction imparfaite ;
- femme de vingt ans : voix naturelle, légère, fine et claire, diction de tous les jours, respirations audibles.

## Livraison

- Titre type : `LYNAE_{CODE}_{CONCEPT}_MO-VICTOR_CW-RAPHAEL` (le titre exact vient du brief).
- Sous-titres : `subs_xl` (cible 52+) ; cartouche du hook blanc sur fond noir en haut.
- Langues de la marque : FR + IT, EN UK, ES, DE.

## Ce qui a déjà fait refaire chez Lynaé (à éviter d'emblée)

- Flacon générique, sans étiquette, trop grand, posé de travers, pipette striée ou trop longue : toujours partir du flacon validé.
- Anatomie interne réaliste : jamais. Une métaphore habitée, lisible d'un coup d'œil.
- Objet qui descend et presse sur une coupe anatomique : bloqué par le filtre ; faire porter le problème par un geste et un objet du quotidien.
- « ménopause », « hormones » dans une réplique : refus fréquents (voix off ou reformulation).
- Concept fondé sur une conséquence générique (« elle ne peut pas s'asseoir ») : ne dit rien du sujet. Chercher le geste que seul ce problème provoque.
