"""Confere o dados.json antes de publicar. Uso: python3 validar.py"""
import json, sys
from datetime import datetime
d = json.load(open("dados.json", encoding="utf-8"))
erros = []
for k in ("verificado", "atualizado"):
    if datetime.fromisoformat(d[k]).tzinfo is None:
        erros.append(k + " sem fuso")
for f in ("abate", "cria", "reproducao"):
    if not (d["atos"].get(f, {}).get("doc") and d["atos"][f].get("inicio")):
        erros.append("ato incompleto: " + f)
pcms, chaves = set(), set()
for x in d["itens"]:
    chave = (x["f"], x["r"], x["s"], x["i"])
    if x["f"] not in d["atos"] or x["s"] not in ("M", "F") or x["i"] not in (0, 1, 2, 3):
        erros.append("item invalido: %s" % x)
    if not isinstance(x["v"], (int, float)) or not 500 <= x["v"] <= 100000:
        erros.append("valor estranho: %s" % x)
    if x["p"] in pcms or chave in chaves:
        erros.append("repetido: %s" % x)
    pcms.add(x["p"]); chaves.add(chave)
if len(d["itens"]) < 100:
    erros.append("poucos itens: %d" % len(d["itens"]))
print("\n".join("ERRO " + e for e in erros) or "OK %d itens, verificado em %s" % (len(d["itens"]), d["verificado"]))
sys.exit(bool(erros))
