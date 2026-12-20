# Contrat : ce qui entre, ce qui sort, comment reprendre

Ce fichier est écrit pour **les autres IA du pipeline** (copywriting, recherche de winners, orchestrateur) autant que pour le skill. Ce qui est décrit ici est stable : un appelant peut s'y fier.

## 1. Appeler le skill

Deux formes d'entrée, mélangeables :

- **Brief libre**, comme l'écrit un humain (« Hook 1 : … / Body : … / persos : … / chansons jointes »). Le skill le transforme lui-même en brief normalisé (§ 2), écrit ce qu'il a compris dans le manifeste (`brief_normalise`) et chaque supposition dans `hypotheses`.
- **Brief normalisé** (JSON ci-dessous), recommandé entre IA : rien n'est à deviner.

Tout champ absent prend sa valeur par défaut. **Seul le texte est obligatoire** (le script, ou de quoi l'écrire en mode `variante` / `hooks`), plus la piste audio pour une chanson.

## 2. Brief normalisé

```json
{
  "mode": "complet",
  "titre": "LYNAE_C91_PETITS-OUVRIERS_MO-VICTOR_CW-RAPHAEL",
  "marque": "lynae",
  "langues": ["fr", "it", "en", "es", "de"],
  "type": "auto",
  "format": "auto",
  "concept": "Idée, ton, univers, ce que le spectateur doit ressentir.",
  "script": {
    "hooks": [
      {"id": 1, "texte": "Texte exact du hook 1.", "caption": "CARTOUCHE DU HOOK 1", "audio": "url ou chemin de la piste (Suno, VO enregistrée) ou null"}
    ],
    "body": {"texte": "Texte exact du body, une phrase par ligne.", "audio": null},
    "repliques": [{"perso": "Claire", "texte": "Réplique dite à l'écran.", "ou": "H1"}]
  },
  "audio_langues": {"it": {"1": "url piste Suno IT version 1", "2": "…"}},
  "verbatims": {"it": {"hooks": {"1": "…"}, "body": "…", "repliques": {"H1": "…"}}},
  "persos": [
    {"nom": "Claire", "role": "héroïne", "age": 56, "description": "…", "impose": "job_id / media_id / element_id ou null", "voix": "voice_id Flora / media_id Higgsfield ou null"}
  ],
  "exemples": [
    {"source": "url | job_id | media_id | nom de projet Higgsfield | chemin", "prendre": ["style", "rythme"], "note": "ce qui plaît dans cet exemple"}
  ],
  "reprise": {"projet": "WV-PETITS-OUVRIERS ou id de projet Higgsfield", "manifeste": "chemin ou url", "hooks": [6, 7]},
  "options": {
    "budget_eur": 40,
    "sous_titres": true,
    "frames": "auto",
    "prises_risque": 2,
    "arret_apres": null,
    "duree_cible_s": null,
    "livraison": null
  },
  "contexte": "Tout ce que l'appelant veut transmettre : lien ou nom du champ de contexte, notes, contraintes."
}
```

| Champ | Valeurs | Défaut |
|---|---|---|
| `mode` | `complet`, `hooks`, `traduction`, `variante`, `plan` (§ 4) | `complet` |
| `titre` | nom des fichiers livrés | `{MARQUE}_{CONCEPT}` en majuscules, sans accents |
| `langues` | sous-ensemble de `fr it en es de` ; `["fr"]` = français seulement | les 5 |
| `type` | `auto`, `voix_off`, `chanson`, `persos`, `drama`, `realiste`, `mixte` | `auto` : détecté (references/types.md) |
| `format` | `auto`, `hooks_body` (hooks + body commun), `chanson_complete`, `simple` (une seule vidéo) | `auto` |
| `script.hooks[].audio` | piste par version : obligatoire pour une chanson ; pour une voix off, absente = voix générée par le skill | — |
| `audio_langues` | pistes Suno par langue (chansons) | absentes : la chanson n'est livrée qu'en FR (dit dans le rapport) |
| `verbatims` | textes traduits fournis | absents : traduits par le skill, rétro-traduction FR dans le rapport |
| `persos[].impose` | perso déjà existant (winner, personne réelle) | absent : casting par le skill (3 options, choix auto) |
| `persos[].voix` | voix déjà validée | absente : 3 propositions, choix auto (`voix.py`) |
| `exemples` | 0 à n exemples ; `prendre` parmi `style`, `rythme`, `casting`, `cadrage`, `ton`, `son`, `tout` | aucun : défauts par type + prod passée la plus proche (references/exemples.md) |
| `options.sous_titres` | `true` : incrustés (taille XL, cible 52+) + `.srt` ; `false` : `.srt` seul | `true` |
| `options.frames` | `auto`, `toujours`, `jamais` (frames de départ) | `auto` : règle de references/types.md § 5 |
| `options.prises_risque` | prises lancées d'emblée sur les plans à risque | 2 |
| `options.arret_apres` | `null`, `plan`, `casting`, `preview` : point de contrôle humain (§ 5) | `null` (100 % autonome) |
| `options.livraison` | dossier ou outil de dépôt des livrables | `/mnt/user-data/outputs` s'il existe, sinon le dossier de travail |

## 3. Ce qui sort

### 3a. Les fichiers

```
{TITRE}/                          vidéos FR : HOOK_{n}_{TITRE}.mp4 (hook n + body), SRT/
{TITRE}_IT/ … _EN/ … _ES/ … _DE/  mêmes fichiers suffixés _IT, _EN…
{TITRE}.zip, {TITRE}_IT.zip …     un zip par langue, ≤ 380 Mio chacun
SOURCES_{TITRE}/                  manifeste.json, prod*.json, jobs.tsv, pistes, extraits de voix,
                                  words_*.json, budget.json, planches de contrôle (quelques Mo)
```

Vidéos 9:16, 720p natif, 24 i/s. Une version par hook (le hook suivi du body). Format `simple` : `VIDEO_{TITRE}.mp4`.

### 3b. Le manifeste (`manifeste.json`)

La mémoire complète de la prod, écrite au fil de l'eau (après chaque étape) et relisible par n'importe quelle IA. C'est lui qui permet de reprendre, de refaire des hooks ou de traduire des mois plus tard.

```json
{
  "workflow": "workflow-victor", "version": "1.0",
  "cree": "2026-12-20T10:02", "maj": "2026-12-20T11:14",
  "etat": {"etape": "clips", "fait": ["contexte", "plan", "assets"], "reste": ["qa", "montage", "langues"]},
  "brief_normalise": {},
  "hypotheses": ["Pas de verbatims IT : traduits par le skill."],
  "decisions": [{"quoi": "type", "choix": "chanson", "pourquoi": "5 pistes Suno jointes"}],
  "higgsfield": {"workspace": "…", "projet": "…", "nom_projet": "WV-PETITS-OUVRIERS", "folder_id": "…"},
  "style": {"bible": "5 lignes", "source": "exemples | défaut du type | prod WV-…"},
  "flacon": {"job": "…", "style": "…"},
  "persos": [{
    "nom": "Claire", "role": "héroïne",
    "options": ["job1", "job2", "job3"], "choix": 2, "scores": [6.5, 8.5, 7.0], "pourquoi": "…",
    "rendu_solo": "job", "planche": "job", "element": "id", "etats": {"avant": "job", "apres": "job"},
    "voix": {"modele": "t2a-elevenlabs-v4-t2a", "voice": "FFXYdAYPzn8Tw8KiHZqg", "extrait": "url Flora", "media_id": "…", "mesures": {}}
  }],
  "lieux": [{"nom": "cuisine", "vues": ["job", "job", "job"], "lumiere": "phrase figée"}],
  "plans": [{
    "id": "H1a", "versions": ["1"], "phrase": "…", "moteur": "happy_wan", "duree": 5,
    "frame": null, "refs": ["job…"], "audio_refs": [], "prompt": "…",
    "prises": [{"job": "…", "verdict": "rejeté", "defauts": ["étiquette qui morphe"]}, {"job": "…", "verdict": "retenu"}],
    "qa": {"mouvement": 3.1, "mots": 1.0, "visuel": "ok"}
  }],
  "audio": {"fr": {"1": {"piste": "…", "source": "suno"}}, "it": {}},
  "livrables": {"fr": {"zip": "…", "fichiers": ["…"]}},
  "budget": {"plafond": 40, "estime": 31.2, "depense": 28.4, "par_poste": {}},
  "a_verifier": ["Voix IT nouvelle : à écouter."],
  "journal": ["Leçon à retenir pour les prochaines prods."],
  "statut": "STATUT: OK — … — 28,40 € — 6 zips"
}
```

Copies du manifeste :
1. `SOURCES_{TITRE}/manifeste.json` (livré avec les vidéos) ;
2. le **Brief du projet Higgsfield** de la prod (`update_project_brief`, `replace_all`) : un résumé lisible de 10 lignes, puis le JSON complet dans un bloc de code. Toute IA qui a accès au workspace retrouve ainsi n'importe quelle prod (`list_projects`, projets `WV-*`, puis `get_project_brief`) ;
3. le **champ de contexte** du pipeline, s'il en existe un (même JSON).

### 3c. Le message de fin

Court (15 lignes au plus), toujours dans cet ordre : ce qui est livré (fichiers, langues), les décisions prises seul qui comptent (type, casting, voix, frames ou références), les points à vérifier (`a_verifier`), le coût en € par poste. **La dernière ligne est toujours :**

```
STATUT: OK|À VÉRIFIER|EN ATTENTE|BLOQUÉ|ÉCHEC — <raison courte> — <coût total en €> — <fichiers livrés>
```

| Statut | Sens | Ce que fait l'appelant |
|---|---|---|
| `OK` | tout est livré, tous les contrôles passent | publier |
| `À VÉRIFIER` | livré, avec des points listés (défaut accepté après le plafond de reprises, voix nouvelle, langue non produite, traduction faite par le skill) | un humain regarde les points listés |
| `EN ATTENTE` | arrêt volontaire à un point de contrôle (`arret_apres`) | valider, puis relancer en reprise (§ 5) |
| `BLOQUÉ` | arrêt avant de dépenser : budget estimé au-dessus du plafond, entrée indispensable manquante (piste d'une chanson), outil indisponible | fournir ce qui manque ou relever le budget, puis relancer en reprise |
| `ÉCHEC` | impossible de livrer (outil en panne, défaut qu'aucune reprise ne corrige sur un plan indispensable) | lire la raison |

## 4. Les modes

| Mode | Entrée minimale | Ce qui est fait | Ce qui est réutilisé |
|---|---|---|---|
| `complet` | brief | tout : plan, assets, clips, contrôles, montage, FR + langues | prods passées comme bibliothèque (voix, flacons stylisés) |
| `hooks` | `reprise.projet` ou `reprise.manifeste` + texte des nouveaux hooks | seulement les plans des nouveaux hooks, puis les nouvelles versions (nouveau hook + body d'origine) et leurs langues | persos (rendus solo, planches, éléments), voix (`media_id`), flacon, décors, bible de style, clips et montage du body |
| `traduction` | `reprise` (prod existante) + `langues` (+ `verbatims`) | les langues demandées, sans toucher au FR | tout ; process d'origine pour une prod faite hors de ce skill (references/traduction.md) |
| `variante` | `reprise` + ce qui change (nouvelle chanson, nouveau produit, nouvelle offre, nouveau perso, nouveau style, nouveau texte) | seulement les plans touchés par le changement, montage recalé | tout le reste |
| `plan` | brief | étapes 0 à 2 : plan de prod + estimation, puis `EN ATTENTE` | — |

**Mode `hooks` sans manifeste** (winner produit avant ce skill) : retrouver le projet Higgsfield du winner (`list_projects`, recherche par nom de concept), lister ses assets et relire les prompts (`list_project_assets`, `get_project_asset_prompt`) pour retrouver rendus solo, planches, flacon et décors ; voix : dans le brief, le champ de contexte ou le projet Flora de la prod. Écrire un manifeste reconstruit avant de produire, et noter dans `hypotheses` ce qui a été deviné.

Numérotation des nouveaux hooks : celle du brief ; sinon, à la suite des hooks existants (un winner à 5 hooks reçoit `HOOK_6`, `HOOK_7`…).

## 5. Points de contrôle et reprise

- `options.arret_apres` arrête la prod proprement, manifeste à jour, avec `STATUT: EN ATTENTE` :
  - `plan` : après le plan de prod et l'estimation (rien n'est dépensé) ;
  - `casting` : après le flacon, le casting (options + choix) et les voix ; les planches et les extraits audio sont dans `SOURCES_{TITRE}/` ;
  - `preview` : après les previews 360p, avant le rendu final et les langues.
- **Reprendre** : rappeler le skill avec le même `mode` et `reprise.manifeste` (ou `reprise.projet`). Le skill relit `etat`, ne refait rien de ce qui est fait, et applique les corrections données en texte libre (« Claire : option 3 », « voix 2 pour le narrateur », « refaire V04, le flacon est trop grand »). Une correction ne refait que ce qu'elle touche (un perso changé = ses clips seulement).
- Une prod interrompue (conteneur redémarré, contexte saturé) se reprend de la même façon : tout ce qui compte est dans le manifeste et sur Higgsfield.

## 6. Ce que le skill ne fait pas

- Il n'écrit pas le concept ni le texte publicitaire à partir de rien (c'est le travail du copywriting) : sans script, il s'arrête en `BLOQUÉ`. En mode `variante` / `hooks`, il peut écrire un hook seulement si le brief le demande explicitement (« écris 3 nouveaux hooks sur ce body »).
- Il ne compose pas de chanson : les pistes Suno viennent de l'appelant.
- Il ne publie rien (Meta, TikTok) et ne modifie aucune prod existante.
- Il ne dépasse jamais le budget : il s'arrête avant.
