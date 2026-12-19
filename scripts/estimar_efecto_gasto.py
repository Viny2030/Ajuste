"""
Efecto de los recortes de crédito sobre el gasto (causal/gasto.py). Guarda
data/causal/gasto.json. No usa la base ni el sitio.

Necesita los ZIP de Presupuesto Abierto en una carpeta (no se versionan):
  https://dgsiaf-repo.mecon.gob.ar/repository/pa/datasets/{año}/credito-mensual-{año}.zip

  python -m scripts.estimar_efecto_gasto CARPETA
"""
import json
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
from causal.gasto import analizar, leer_mensual  # noqa: E402

ANIOS = range(2022, 2026)
SALIDA = RAIZ / "data" / "causal" / "gasto.json"


def _redondear(o):
    if isinstance(o, dict):
        return {k: _redondear(v) for k, v in o.items()}
    if isinstance(o, list):
        return [_redondear(v) for v in o]
    return float(f"{o:.4g}") if isinstance(o, float) else o


def main(carpeta: str, salida: Path = SALIDA) -> int:
    mensual = pd.concat([leer_mensual(Path(carpeta) / f"credito-mensual-{a}.zip") for a in ANIOS], ignore_index=True)
    r = _redondear(analizar(mensual))
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(r["muestra"])
    for h in ("G1_resto_del_anio", "G2_tres_meses"):
        print(h, {k: v for k, v in r[h].items() if k != "cumple"})
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
