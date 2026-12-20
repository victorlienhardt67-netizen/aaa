#!/usr/bin/env python3
"""Suivi des coûts d'une prod, en euros (aucune limite : on mesure ce que coûte une vidéo, langues et reprises comprises).

  python3 couts.py init [--tarif muse=2.75 ...]                  # crée couts.json dans le dossier courant
  python3 couts.py estime muse=42 happy_wan=180 image=40 flora=8 heygen=12 [--marge 0.2]
      Chiffre le plan de prod (secondes de clips, nombre d'images, générations Flora, crédits HeyGen…)
      + une marge de reprises. Sert à annoncer le coût prévu, jamais à bloquer.
  python3 couts.py ajoute happy_wan=6 --note "V04 reprise 1"   # dépense lancée (au lancement du job)
  python3 couts.py solde higgsfield 2337.99  # solde relevé (début de prod, puis après chaque lot)
  python3 couts.py etat [--json]             # dépensé par poste, comparé à l'estimation

Postes : muse, happy_wan, magi_2, genjutsu (secondes) · image (images) · higgsfield (crédits bruts)
         flora (générations, estimation) · flora_usd (coût réel Flora en $) · heygen (crédits HeyGen).
Le solde Higgsfield relevé sert de contrôle : si la baisse réelle dépasse le registre, c'est elle qui compte
(attention, le solde est celui de tout le workspace : une autre prod en parallèle le fait baisser aussi).
"""
import argparse, datetime, json, os, sys

F = "couts.json"
EUR_CREDIT_HF = 0.05      # ≈ 1 € les 20 crédits (estimation de Victor, 16/12/2026)
EUR_CREDIT_HEYGEN = 0.085 # HeyGen Pro 99 $/mois pour 1000 crédits
EUR_PAR_USD = 0.92
PROMO_MUSE_FIN = datetime.date(2026, 12, 22)

def tarifs_defaut():
    muse = 1.0 if datetime.date.today() <= PROMO_MUSE_FIN else 2.75   # 2,75 annoncé hors promo : vérifier avec estimate_video_cost
    return {   # crédits Higgsfield par unité, sauf flora / flora_usd / heygen
        "muse": muse, "happy_wan": 2.0, "magi_2": 2.5, "genjutsu": 2.4, "image": 2.0, "higgsfield": 1.0,
        "flora": 0.12, "flora_usd": 1.0, "heygen": 1.0}

def eur(poste, q, T):
    if poste in ("flora", "flora_usd"): return q * T[poste] * EUR_PAR_USD
    if poste == "heygen": return q * T[poste] * EUR_CREDIT_HEYGEN
    if poste not in T: raise SystemExit(f"poste inconnu : {poste} (postes : {', '.join(T)})")
    return q * T[poste] * EUR_CREDIT_HF

def load():
    if not os.path.exists(F): raise SystemExit("couts.json absent : lancer d'abord `couts.py init`")
    return json.load(open(F))

def save(B): json.dump(B, open(F, "w"), indent=1, ensure_ascii=False)

def pairs(items):
    out = []
    for it in items:
        k, _, v = it.partition("=")
        if not v: raise SystemExit(f"format attendu poste=quantité : {it}")
        out.append((k.strip(), float(v)))
    return out

def depense(B):
    reg = sum(l["eur"] for l in B["lignes"])
    s = B.get("soldes", {}).get("higgsfield")
    reel_hf = (s["debut"] - s["dernier"]) * EUR_CREDIT_HF if s else None
    reg_hf = sum(l["eur"] for l in B["lignes"] if l["poste"] not in ("flora", "flora_usd", "heygen"))
    if reel_hf is not None and reel_hf > reg_hf: reg += reel_hf - reg_hf
    return reg, reel_hf

def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    i = sp.add_parser("init"); i.add_argument("--tarif", nargs="*", default=[])
    e = sp.add_parser("estime"); e.add_argument("items", nargs="+"); e.add_argument("--marge", type=float, default=0.2)
    a = sp.add_parser("ajoute"); a.add_argument("items", nargs="+"); a.add_argument("--note", default="")
    s = sp.add_parser("solde"); s.add_argument("service"); s.add_argument("valeur", type=float)
    t = sp.add_parser("etat"); t.add_argument("--json", action="store_true")
    a_ = ap.parse_args()

    if a_.cmd == "init":
        T = tarifs_defaut(); T.update({k: v for k, v in pairs(a_.tarif)})
        save({"tarifs": T, "estimation": None, "lignes": [], "soldes": {}}); print(f"suivi des coûts créé, tarifs {T}"); return
    B = load(); T = B["tarifs"]

    if a_.cmd == "estime":
        lignes = [(k, q, eur(k, q, T)) for k, q in pairs(a_.items)]; base = sum(x[2] for x in lignes); tot = base * (1 + a_.marge)
        for k, q, v in lignes: print(f"  {k:10s} {q:7.1f}  {v:6.2f} €")
        print(f"  base {base:.2f} € + reprises {a_.marge:.0%} = {tot:.2f} € (estimation)")
        B["estimation"] = {"lignes": lignes, "base": round(base, 2), "total": round(tot, 2), "marge": a_.marge}; save(B)
        return
    if a_.cmd == "ajoute":
        for k, q in pairs(a_.items):
            B["lignes"].append({"poste": k, "qte": q, "eur": round(eur(k, q, T), 4), "note": a_.note, "t": datetime.datetime.now().isoformat(timespec="seconds")})
        save(B); d, _ = depense(B); print(f"dépensé {d:.2f} €")
    if a_.cmd == "solde":
        S = B.setdefault("soldes", {}); x = S.get(a_.service)
        S[a_.service] = {"debut": a_.valeur, "dernier": a_.valeur} if not x else {"debut": x["debut"], "dernier": a_.valeur}; save(B)
        print(f"{a_.service} : début {S[a_.service]['debut']}, dernier {a_.valeur}"); return
    if a_.cmd == "etat":
        d, reel = depense(B); par = {}
        for l in B["lignes"]: par[l["poste"]] = par.get(l["poste"], 0) + l["eur"]
        est = (B.get("estimation") or {}).get("total")
        res = {"depense_eur": round(d, 2), "estimation_eur": est,
               "par_poste": {k: round(v, 2) for k, v in par.items()}, "higgsfield_reel_eur": None if reel is None else round(reel, 2)}
        if a_.json: print(json.dumps(res, ensure_ascii=False))
        else: print(f"{d:.2f} € dépensés" + (f" (estimation {est:.2f} €)" if est is not None else "") + f" ; par poste {res['par_poste']}" + (f" ; Higgsfield réel {reel:.2f} €" if reel is not None else ""))

if __name__ == "__main__": main()
