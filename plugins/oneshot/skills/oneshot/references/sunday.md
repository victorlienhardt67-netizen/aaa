# SUNDAY — prod de référence (Venalys US, 29/08/2026)

La prod qui a servi à écrire ce skill. À relire pour le niveau de détail attendu, pas pour la recopier : personnages et décors sont neufs à chaque production.

## Pitch

Duke, motard de 55 ans, ne peut plus s'asseoir sur sa moto à cause de ses hémorroïdes. Il regarde son groupe partir sans lui, se cache derrière la porte de garage, commande le produit, et reprend la route.

## Bible de style

- Rendu : 3D CG qualité long-métrage, ni photoréaliste ni cartoon plat
- Proportions : 6 têtes, épaules très larges, ventre plein
- Lumière : doré rasant du matin sur les plans moto / bleu plat d'intérieur sur les plans de défaite
- Director's note : le sujet n'est jamais la douleur, c'est le manque

| Rôle | Hex |
|---|---|
| Chrome froid | `#B8BEC4` |
| Cuir noir usé | `#2E2A28` |
| Rouge réservoir | `#A8342B` |
| Or de bitume | `#D9A75B` |
| Bleu canapé | `#4A5A6B` |

## Reference Elements créés

| Nom | ID | Rôle |
|---|---|---|
| `SUNDAY-Duke` | `7dacf505-54ec-4519-b41a-14ca0ca26f4b` | personnage unique |
| `SUNDAY-Moto` | `88db67ab-f8ae-49d0-89f9-98bb8b34d7e1` | cruiser, la selle est le point narratif |
| `SUNDAY-Garage` | `f161bd5e-43a7-4da8-8d85-9566f8971aa2` | décor principal, 7 plans |
| `SUNDAY-Salon` | `d3b131ec-2dd5-41f9-8a4a-5474ff259487` | plans 8 et 9 |
| `SUNDAY-Cuisine` | `4c6525d7-81c9-407f-83f2-326640f420d0` | plan 10 |
| `SUNDAY-Route` | `5449492c-ddc6-49da-bde2-b91bffcefa4c` | plan 12 |
| `SUNDAY-Bouee` | `b209b11c-81d3-4ee3-9abe-ed9612c39de2` | marqueur de gêne, plans 5 et 11 |
| `Venalys-Collagen-Pot-1` | `161cbde0-49c5-4de9-9e94-cf9a72d77554` | produit, réutilisable sur toutes les prods Venalys |

## Découpage

| # | TC | Contenu | Dialogue |
|---|---|---|---|
| 1 | 0–2.5 | Il retire la housse, la moto apparaît. Son visage est déjà inquiet. | — |
| 2 | 2.5–5 | Inserts serrés : gants, boucle de casque, botte au sol. | — |
| 3 | 5–8 | **L'ÉCHEC.** Au contact de la selle il bondit, main sur les fesses, bouche ouverte. | *"AH — nope."* |
| 4 | 8–10 | Debout à côté, il se masse, le casque tombe. | — |
| 5 | 10–12.5 | La bouée sur l'établi. Il la regarde. Ne la prend pas. | — |
| 6 | 12.5–15 | Accroupi derrière la porte à moitié baissée, il salue le groupe qui passe. | — |
| 7 | 15–17 | La housse retombe, sa main reste dessus. | — |
| 8 | 17–19 | Salon bleu, assis de travers sur une fesse, téléphone. | — |
| 9 | 19–22 | Sur l'écran, la fiche produit. Le pouce appuie sur acheter. | *"...worth a shot."* |
| 10 | 22–24.5 | Cuisine, il avale une gélule. | — |
| 11 | 24.5–27.5 | **LA RIME.** Même cadre exact que le 3, il s'assoit complètement. Bouée intacte au fond. | — |
| 12 | 27.5–30 | Il reprend sa place dans la ligne, vrai sourire. | *"Missed you boys."* |

## Le plan clé, mot pour mot

> Shot 3 (5-8s): LOCKED-OFF SIDE VIEW, 35mm at saddle height, camera square on the left flank of the bike, motorcycle and man framed knee to head, open garage door and golden light wedge behind. He swings a leg over, one boot stays planted on the floor, his weight drops toward the black leather saddle - and the instant he touches it he rockets upward off the seat, hips clear, one hand clapped flat to his own backside over his jeans, the other locked on the bar. Eyes screwed shut, mouth wide open mid-shout. Huge readable comic pain.

## Réglages de la génération finale

`seedance_2_5` · `mode: omni_reference` · `duration: 30` · `9:16` · `720p` · `generate_audio: true` · `declined_preset_id` renseigné · frame 1 en `start_image` · 10 `image_references` · 195 crédits
