"""
Descompone la variación real del crédito en inflación, punto de partida y normas
(causal/descomposicion.py) y guarda data/causal/ajuste.json. Solo lee la base.

  python -m scripts.descomponer_ajuste
  python -m scripts.descomponer_ajuste --db sqlite:///C:/ruta/sql_app.db
"""
import argparse
import json
import os
import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
from causal.descomposicion import contrastar_normas, descomponer, inflacion_anual, resumir  # noqa: E402

SALIDA = RAIZ / "data" / "causal" / "ajuste.json"
MACRO = RAIZ / "data" / "seeds" / "macro_indices.csv"
DEUDA = "7."  # inciso 7: servicio de la deuda

SQL_CREDITO = """
    SELECT ejercicio, inciso_id || '.' || principal_id AS objeto,
           MAX(inciso_desc) || ' / ' || MAX(principal_desc) AS descripcion,
           SUM(monto_original) AS original, SUM(monto_vigente) AS vigente
    FROM presupuesto_base GROUP BY ejercicio, inciso_id, principal_id
"""
# Control: el mismo cálculo abierto por programa. Encuentra recortes en pesos que
# dentro de un objeto se compensan, pero cuenta como recorte a todo programa que
# cambió de nombre: da el mínimo de licuación, así como SQL_CREDITO da el máximo.
SQL_POR_PROGRAMA = """
    SELECT ejercicio, UPPER(TRIM(programa_desc)) || '|' || inciso_id || '.' || principal_id AS objeto,
           MAX(programa_desc) AS descripcion,
           SUM(monto_original) AS original, SUM(monto_vigente) AS vigente
    FROM presupuesto_base GROUP BY ejercicio, UPPER(TRIM(programa_desc)), inciso_id, principal_id
"""
# las filas CREDITO-VIGENTE-* son sintéticas (scripts/sync_modificaciones.py): salen
# del mismo crédito oficial, así que contrastarlo con ellas no probaría nada
SQL_NORMAS = """
    SELECT fecha_boletin, norma_id, aumento, reduccion FROM modificaciones
    WHERE norma_id NOT LIKE 'CREDITO-VIGENTE%'
"""


def _billones(v):
    return f"{v / 1e12:+.1f}"


def calcular(credito: pd.DataFrame, por_programa: pd.DataFrame, normas: pd.DataFrame, macro: pd.DataFrame) -> dict:
    precios = inflacion_anual(macro)
    normas = normas.assign(ejercicio=normas["fecha_boletin"].astype(str).str[:4].astype(int))
    salida = {"unidad": "pesos promedio del año base de cada comparación", "comparaciones": []}
    anios = sorted(credito["ejercicio"].unique())
    for a0, a1 in zip(anios, anios[1:]):
        p = precios.loc[a1, "nivel"] / precios.loc[a0, "nivel"]
        d = descomponer(credito, a0, a1, p)
        orden = d.sort_values("variacion_real")
        salida["comparaciones"].append({
            "desde": int(a0), "hasta": int(a1), "precios": float(p), "meses_ipc": int(precios.loc[a1, "meses"]),
            "parcial": bool(precios.loc[a1, "meses"] < 12),
            "total": resumir(d), "sin_deuda": resumir(d[~d["objeto"].str.startswith(DEUDA)]),
            "licuacion_minima_pct": resumir(descomponer(por_programa, a0, a1, p))["pct_de_la_caida_por_licuacion"],
            "objetos": orden.round(0).to_dict("records"),
        })
    salida["contraste_da"] = contrastar_normas(credito, normas)
    return salida


def main(db: str, salida: Path = SALIDA) -> int:
    motor = create_engine(db)
    with motor.connect() as con:
        credito = pd.read_sql(text(SQL_CREDITO), con)
        por_programa = pd.read_sql(text(SQL_POR_PROGRAMA), con)
        normas = pd.read_sql(text(SQL_NORMAS), con)
    r = calcular(credito, por_programa, normas, pd.read_csv(MACRO))
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    for c in r["comparaciones"]:
        for alcance in ("total", "sin_deuda"):
            t = c[alcance]
            print(f"{c['desde']}->{c['hasta']}{' (parcial)' if c['parcial'] else ''} {alcance:<9} precios x{c['precios']:.2f} | "
                  + " | ".join(f"{k} {_billones(v)} ({t['pct_base'][k]:+.1f}%)" for k, v in t["pesos_base"].items())
                  + f" | compensado {t['inflacion_compensada_pct']:.0f}% | caen {t['objetos_que_caen']}/{t['objetos']}, "
                    f"{t['objetos_con_recorte_nominal']} con recorte nominal | licuación {t['pct_de_la_caida_por_licuacion']:.0f}% de la caída")
        print(f"    abierto por programa, licuación {c['licuacion_minima_pct']:.0f}% de la caída")
    for f in r["contraste_da"]:
        print("DA", {k: (v if k in ("ejercicio", "cobertura_pct") else _billones(v)) for k, v in f.items()})
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=os.environ.get("DATABASE_URL", "sqlite:///sql_app.db"))
    sys.exit(main(ap.parse_args().db))
