#!/usr/bin/env python3
"""Garde-fou du budget d'une prod (40 € par défaut, traductions et reprises comprises). Tout en euros.

  python3 budget.py init [--plafond 40] [--tarif muse=2.75 ...]      # crée budget.json dans le dossier courant
  python3 budget.py estime muse=42 happy_wan=180 image=40 flora=8 heygen=12 [--marge 0.2]
      Chiffre le plan de prod (secondes de clips, nombre d'images, générations Flora, crédits HeyGen…)
      + une marge de reprises. Code de sortie 3 si le total dépasse le plafond : réduire le plan ou s'arrêter.
  python3 budget.py peut happy_wan=6          # avant chaque reprise : 0 si ça tient dans le reste, 3 sinon
  python3 budget.py ajoute happy_wan=6 --note "V04 reprise 1"   # dépense lancée (au lancement du job)
  python3 budget.py solde higgsfield 2337.99  # solde relevé (début de prod, puis après chaque lot)
  python3 budget.py etat [--json]             # dépensé, reste, alerte à 80 %, dépassement

Postes : muse, happy_wan, magi_2, genjutsu (secondes) · image (images) · higgsfield (crédits bruts)
         flora (générations, estimation) · flora_usd (coût réel Flora en $) · heygen (crédits HeyGen).
Le solde Higgsfield relevé sert de contrôle : si la baisse réelle dépasse le registre, c'est elle qui compte
(attention, le solde est celui de tout le workspace : une autre prod en parallèle le fait baisser aussi).
"""
import argparse, datetime, json, os, sys

F = "budget.json"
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
    if not os.path.exists(F): raise SystemExit("budget.json absent : lancer d'abord `budget.py init`")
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
    i = sp.add_parser("init"); i.add_argument("--plafond", type=float, default=40.0); i.add_argument("--tarif", nargs="*", default=[])
    e = sp.add_parser("estime"); e.add_argument("items", nargs="+"); e.add_argument("--marge", type=float, default=0.2)
    p = sp.add_parser("peut"); p.add_argument("items", nargs="+")
    a = sp.add_parser("ajoute"); a.add_argument("items", nargs="+"); a.add_argument("--note", default="")
    s = sp.add_parser("solde"); s.add_argument("service"); s.add_argument("valeur", type=float)
    t = sp.add_parser("etat"); t.add_argument("--json", action="store_true")
    a_ = ap.parse_args()

    if a_.cmd == "init":
        T = tarifs_defaut(); T.update({k: v for k, v in pairs(a_.tarif)})
        save({"plafond": a_.plafond, "tarifs": T, "estimation": None, "lignes": [], "soldes": {}}); print(f"budget {a_.plafond:.0f} €, tarifs {T}"); return
    B = load(); T = B["tarifs"]; cap = B["plafond"]

    if a_.cmd == "estime":
        lignes = [(k, q, eur(k, q, T)) for k, q in pairs(a_.items)]; base = sum(x[2] for x in lignes); tot = base * (1 + a_.marge)
        for k, q, v in lignes: print(f"  {k:10s} {q:7.1f}  {v:6.2f} €")
        print(f"  base {base:.2f} € + reprises {a_.marge:.0%} = {tot:.2f} € / plafond {cap:.0f} €")
        B["estimation"] = {"lignes": lignes, "base": round(base, 2), "total": round(tot, 2), "marge": a_.marge}; save(B)
        if tot > cap: print("DÉPASSEMENT : réduire le plan (durées, prises) ou s'arrêter avec STATUT: BLOQUÉ"); sys.exit(3)
        return
    if a_.cmd == "peut":
        v = sum(eur(k, q, T) for k, q in pairs(a_.items)); d, _ = depense(B)
        ok = d + v <= cap; print(f"{'OK' if ok else 'NON'} : {v:.2f} € demandés, {cap - d:.2f} € restants"); sys.exit(0 if ok else 3)
    if a_.cmd == "ajoute":
        for k, q in pairs(a_.items):
            B["lignes"].append({"poste": k, "qte": q, "eur": round(eur(k, q, T), 4), "note": a_.note, "t": datetime.datetime.now().isoformat(timespec="seconds")})
        save(B); d, _ = depense(B); print(f"dépensé {d:.2f} € / {cap:.0f} €"); sys.exit(3 if d > cap else 0)
    if a_.cmd == "solde":
        S = B.setdefault("soldes", {}); x = S.get(a_.service)
        S[a_.service] = {"debut": a_.valeur, "dernier": a_.valeur} if not x else {"debut": x["debut"], "dernier": a_.valeur}; save(B)
        print(f"{a_.service} : début {S[a_.service]['debut']}, dernier {a_.valeur}"); return
    if a_.cmd == "etat":
        d, reel = depense(B); par = {}
        for l in B["lignes"]: par[l["poste"]] = par.get(l["poste"], 0) + l["eur"]
        st = "DÉPASSÉ" if d > cap else ("ALERTE" if d > 0.8 * cap else "OK")
        res = {"statut": st, "depense_eur": round(d, 2), "plafond_eur": cap, "reste_eur": round(cap - d, 2),
               "par_poste": {k: round(v, 2) for k, v in par.items()}, "higgsfield_reel_eur": None if reel is None else round(reel, 2),
               "estimation_eur": (B.get("estimation") or {}).get("total")}
        if a_.json: print(json.dumps(res, ensure_ascii=False))
        else: print(f"{st} : {d:.2f} € dépensés / {cap:.0f} € (reste {cap - d:.2f} €) ; par poste {res['par_poste']}" + (f" ; Higgsfield réel {reel:.2f} €" if reel is not None else ""))
        sys.exit(3 if st == "DÉPASSÉ" else 0)

if __name__ == "__main__": main()
