"""Tests de causal/descomposicion.py y scripts/descomponer_ajuste.py. Sin red."""
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from causal.descomposicion import contrastar_normas, descomponer, inflacion_anual, resumir  # noqa: E402


def _credito(*filas):
    return pd.DataFrame(filas, columns=["ejercicio", "objeto", "descripcion", "original", "vigente"])


# precios x2: A se congela, B se actualiza justo, C baja en pesos, D es nuevo
CREDITO = _credito((2023, "1.1", "A", 80, 100), (2024, "1.1", "A", 100, 100),
                   (2023, "2.1", "B", 100, 100), (2024, "2.1", "B", 100, 200),
                   (2023, "3.1", "C", 100, 100), (2024, "3.1", "C", 100, 60),
                   (2024, "4.1", "D", 0, 40))


def test_descomposicion_a_mano():
    d = descomponer(CREDITO, 2023, 2024, 2.0).set_index("objeto")
    partes = d[["inflacion", "punto_de_partida", "normas", "variacion_real"]]
    assert partes.loc["1.1"].tolist() == [-50, 0, 0, -50]
    assert partes.loc["2.1"].tolist() == [-50, 0, 50, 0]
    assert partes.loc["3.1"].tolist() == [-50, 0, -20, -70]
    assert partes.loc["4.1"].tolist() == [0, 0, 20, 20]
    assert d["recorte_nominal"].tolist() == [0, 0, -40, 0]
    assert d["licuacion"].tolist() == [-50, 0, -30, 0]


@pytest.mark.parametrize("p", [0.9, 1.0, 1.42, 3.197])
def test_los_sumandos_dan_exactamente_la_variacion_real(p):
    d = descomponer(CREDITO, 2023, 2024, p)
    assert (d["inflacion"] + d["punto_de_partida"] + d["normas"]).tolist() == pytest.approx(d["variacion_real"].tolist())
    cae = d[d["variacion_real"] < 0]
    assert (cae["recorte_nominal"] + cae["licuacion"]).tolist() == pytest.approx(cae["variacion_real"].tolist())


def test_resumen():
    r = resumir(descomponer(CREDITO, 2023, 2024, 2.0))
    assert r["pct_base"]["variacion_real"] == pytest.approx(-100 / 3)
    assert (r["objetos"], r["objetos_que_caen"], r["objetos_con_recorte_nominal"]) == (4, 2, 1)
    assert r["pct_de_la_caida_por_licuacion"] == pytest.approx(100 * 80 / 120)
    assert r["inflacion_compensada_pct"] == pytest.approx(100 * 50 / 150)


def test_inflacion_anual_promedio_y_meses():
    macro = pd.DataFrame({"fecha": ["2023-01-31", "2023-02-28", "2024-01-31", "2024-01-31"],
                          "indicador": ["IPC_variacion_mensual"] * 3 + ["TC_mayorista_bcra"], "valor": [0, 100, 50, 999]})
    r = inflacion_anual(macro)
    assert r["nivel"].tolist() == pytest.approx([1.5, 3.0])
    assert r["meses"].tolist() == [2, 1]


def test_contraste_con_las_da():
    normas = pd.DataFrame({"ejercicio": [2024, 2024], "aumento": [140.0, 0], "reduccion": [0, 40.0]})
    r = contrastar_normas(CREDITO, normas)
    assert [f["ejercicio"] for f in r] == [2024]
    assert (r[0]["neto_da"], r[0]["cambio_oficial"], r[0]["cobertura_pct"]) == (100, 100, 100)


def test_script_de_punta_a_punta(tmp_path):
    """Lee la base sin modificarla y deja afuera las filas sintéticas."""
    import json
    import sqlite3
    from scripts import descomponer_ajuste as s
    ruta = tmp_path / "t.db"
    con = sqlite3.connect(ruta)
    con.execute("create table presupuesto_base (ejercicio int, inciso_id text, inciso_desc text, principal_id text,"
                " principal_desc text, programa_desc text, monto_original real, monto_vigente real)")
    con.executemany("insert into presupuesto_base values (?,'1','Personal','1','Permanente',?,?,?)",
                    [(2023, "X", 40, 50), (2023, "Y", 40, 50), (2024, "X", 50, 240), (2024, "Y", 50, 10)])
    con.execute("create table modificaciones (fecha_boletin text, norma_id text, aumento real, reduccion real)")
    con.executemany("insert into modificaciones values (?,?,?,?)",
                    [("2024-03-01", "DA-1-2024", 150, 0), ("2024-03-01", "CREDITO-VIGENTE-2024", 999, 0)])
    con.commit()
    con.close()
    antes = ruta.read_bytes()
    assert s.main(f"sqlite:///{ruta}", tmp_path / "causal" / "r.json") == 0
    assert ruta.read_bytes() == antes
    r = json.loads((tmp_path / "causal" / "r.json").read_text(encoding="utf-8"))
    assert r["contraste_da"][0]["cobertura_pct"] == pytest.approx(100)
    # el recorte de Y lo tapa el aumento de X: solo se ve abriendo por programa
    assert r["comparaciones"][0]["total"]["pct_de_la_caida_por_licuacion"] == pytest.approx(100)
    assert r["comparaciones"][0]["licuacion_minima_pct"] < 20
    assert r["comparaciones"][0]["precios"] == pytest.approx(3.197, abs=0.01)  # el deflactor que publica el sitio
