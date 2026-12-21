# Workflow Victor

Fabrique une pub vidéo Lynaé de bout en bout, sans intervention, à partir d'un brief : plan de prod, casting, voix, clips, contrôle de chaque clip, montage, puis les versions italienne, anglaise (UK), espagnole et allemande. Pas de limite de budget : le skill chiffre la prod avant de lancer et donne le coût réel en euros à la fin.

## Ce qu'il faut avant de l'utiliser

- Claude avec ce plugin installé (fichier `workflow-victor.plugin`).
- Les connecteurs **Higgsfield** (membre du workspace Lynaé : le flacon, la page produit et les voix validées y sont rangés), **Flora** (voix) et **HeyGen** (doublage des répliques dans les autres langues), avec des crédits.
- Un environnement qui exécute du Python : `ffmpeg`, `numpy`, `Pillow`, `librosa`, `soundfile`, `faster-whisper` (le skill les installe s'ils manquent).

## L'utiliser

Coller un brief (texte des hooks et du body, chansons jointes s'il y en a, persos, exemples éventuels) et dire « workflow victor ». Options utiles, à écrire dans le brief :
- « FR seulement » si les 4 langues ne sont pas voulues ;
- « arrête-toi après le plan / le casting / la preview » pour valider à une étape, puis relancer avec les corrections ;
- « nouveaux hooks pour WV-… » pour refaire seulement des hooks d'une prod existante, avec les mêmes persos.

Le skill répond par les fichiers livrés, les décisions qu'il a prises seul, les points à vérifier à l'oreille ou à l'œil, le coût en euros, et une dernière ligne `STATUT: …`. Le détail du format d'entrée et de sortie, pour brancher une autre IA, est dans `skills/workflow-victor/references/contrat.md`.
