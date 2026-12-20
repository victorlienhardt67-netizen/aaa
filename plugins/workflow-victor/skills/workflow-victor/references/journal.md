# Journal : ce que les prods ont appris

Lu à l'étape 0. Les fichiers du skill sont en lecture seule une fois installés : **une leçon nouvelle s'écrit dans `manifeste.journal`** (une ligne : constat → règle qui l'évite) et dans le champ de contexte du pipeline s'il existe. Un humain les reporte ici à la version suivante du skill.

## Décisions de Victor (règles fixes)

- 20/12/2026 : Muse Video 2 **uniquement** pour les plans où quelqu'un parle à l'écran ; **Happy Wan 720p** pour tout plan muet ; MAGI-2 en secours. Kling, Omni et Seedance ne servent plus aux nouvelles prods.
- 20/12/2026 : vidéo mixte = **une seule voix** choisie au début, reprise en voix off (Flora) et en `@Audio` des clips Muse. Fin de la « double vidéo » (vidéo parlée en fond + b-roll par-dessus).
- 20/12/2026 : chaque vidéo FR se traduit en IT, EN UK, ES, DE ; traduction en 80/20 (on ne refait rien d'inutile ; éléments clés en Genjutsu Lite, jamais de plan régénéré pour une étiquette).
- 26/11/2026 : 3 options par perso principal, puis planche complète de l'option retenue.
- 22/11/2026 : drama → décor jamais redessiné (trois vues vides par lieu) ; chanson → références très complètes, un plan par moment clé.
- 16/11/2026 : livraison 720p natif, un zip ≤ 400 Mio, sous-titres XL pour la cible 55+ ; coupes franches, transitions rares ; plus d'iris rond.
- 16/12/2026 : ne jamais modifier la prod FR pour faciliter la traduction.

## Constats techniques

- Muse copie la voix d'un extrait de 12-15 s en `@Audio` (test du 20/12, validé « c'est top ») ; toujours écrire la réplique, sinon le perso répète l'extrait.
- Happy Wan : `start_image` et références ne se combinent pas ; `generate_audio: false` ne baisse pas le prix ; ajoute parfois une musique (`No music`).
- Banc d'essai du 20/12 : Muse a le meilleur jeu d'acteur ; les trois moteurs se valent en UGC réaliste et sur l'étiquette (Happy Wan un peu flou en mouvement) ; MAGI-2 respecte le mieux le décor.
- `voix.py` (20/12) : sur le profil femme:55, Ingrid 0,93, Gacrux 0,93, Sulafat 0,82 ; Victor avait choisi Ingrid à l'oreille. Seuil d'écart entre clips d'un perso relevé à 2,5 demi-tons (un clip validé était à 2).
- `montage.py` (20/12) : réplique calée à 0 image près en `duck` et en `insert` ; mode dialogue testé ; rendu sans `voice` identique à l'ancien.
- Whisper n'est pas un goulot (~30 s par chanson de 2 min 40, modèle `small`) ; passer l'audio en tableau float32 16 kHz (le chemin de fichier plante avec av).
- HeyGen : un job par réplique, `enableDynamicDuration: false` → 0 débordement, 6 crédits au lieu de 16 (16/12).
- Genjutsu Lite : image 2 images en retard, ~5 % plus sombre : recaler (16/12).
- Une traduction faite en régénérant frames + répliques pour des étiquettes : 34 € et la voix validée perdue ; la même avec Genjutsu + HeyGen ≈ 16 € (16/12).

## Ce qui faisait perdre du temps (avant)

| Cause | Règle |
|---|---|
| Recoder transcription, découpe, sous-titres à chaque prod | `montage.py` tel quel |
| Rendu lent, upscale inutile | 720p natif, ~2 min par version |
| Zip au-dessus de 400 Mio | débit calculé pour ≤ 380 Mio |
| Flacon raté (taille, étiquette) sur 14 prods sur 15 | flacon stylisé fait en premier, contrôlé, réutilisé |
| Clips figés (7 prods sur 15) | « mouvement continu » + contrôle à réception |
| Méthode changée en cours de prod | plan de prod figé avant la première image |
| Attendre sans rien faire pendant la file vidéo | transcription, sous-titres, langues préparés pendant la file |
| Sorties d'outils longues qui saturent la conversation | scripts silencieux, planches en fichier, jamais de JSON complet affiché |
