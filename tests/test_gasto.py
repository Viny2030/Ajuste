"""Tests de causal/gasto.py. Sin red."""
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from causal import gasto as g  # noqa: E402


def _filas(programa, vigente, devengado, inciso="3"):
    return pd.DataFrame({"ejercicio": 2024, "mes": range(1, 13), "jurisdiccion_id": "50", "entidad_id": "0",
                         "programa_id": programa, "inciso_id": inciso, "vigente": vigente, "devengado": devengado})


def test_armar_casos_a_mano():
    recorte = [100.0, 0, 0, -20] + [0] * 8
    d = g.armar_casos(pd.concat([_filas("A", recorte, [5.0] * 12), _filas("B", [100.0] + [0] * 11, [10.0] * 12),
                                 _filas("C", [100.0, 0, 0, -95] + [0] * 8, [1.0] * 12),
                                 _filas("D", [100.0, 0, 0, 50] + [0] * 8, [1.0] * 12)])).set_index(["programa_id", "mes"])
    a = d.loc[("A", 4)]
    assert (a["recorte"], a["recortado"], a["ritmo"]) == (pytest.approx(0.2), 1, pytest.approx(0.15))
    assert a["gasto_resto"] == pytest.approx(0.45)        # 9 meses x 5 / 100
    assert a["gasto_corto"] == pytest.approx(0.15)        # mayo a julio, sin el mes del recorte
    assert a["ejecucion_final"] == pytest.approx(60 / 80)
    assert d.loc[("A", 3), "recortado"] == 0              # antes del recorte sirve de comparación
    assert ("A", 5) not in d.index                        # después, ya no
    assert ("C", 4) not in d.index and ("D", 4) not in d.index  # se mudó / aumentó
    assert (d.loc["B"]["recorte"] == 0).all() and len(d.loc["B"]) == 8


def test_leer_mensual(tmp_path):
    cab = ",".join([*g.COLUMNAS, "programa_desc"])
    fila = '2024,4,50,0,16,{},"-10,5","3,25",X'
    ruta = tmp_path / "c.zip"
    with zipfile.ZipFile(ruta, "w") as z:
        z.writestr("c.csv", "\n".join([cab, fila.format(3), fila.format(7)]))
    d = g.leer_mensual(ruta)
    assert len(d) == 1  # sin deuda
    assert (d.iloc[0]["vigente"], d.iloc[0]["devengado"], d.iloc[0]["mes"]) == (-10.5, 3.25, 4)


def _simulado(llega, adelanto=0.0, n=1200, semilla=0):
    """Los que gastan lento son más recortados. `llega`: parte del recorte que
    baja el gasto. `adelanto`: los recortados ya gastaban menos antes."""
    azar = np.random.default_rng(semilla)
    partes = []
    for i in range(n):
        lento = azar.random()
        vig, dev = np.zeros(12), np.maximum(0, 8 * (1 - 0.6 * lento) + azar.normal(0, 0.4, 12))
        vig[0] = 100.0
        if azar.random() < 0.05 + 0.3 * lento:
            m, corte = azar.integers(5, 10), azar.uniform(5, 30)
            vig[m - 1] = -corte
            dev[m - 1:] -= llega * corte / (13 - m)
            dev[m - 4:m - 1] -= adelanto * corte / 3
        partes.append(_filas(str(i), vig, dev))
    return pd.concat(partes)


def test_recupera_cuanto_llega_al_gasto():
    r = g.analizar_resultado(g.armar_casos(_simulado(0.5)), "gasto_resto", 100)
    assert r["efecto"]["perdida"] == pytest.approx(0.5, abs=0.1)
    assert r["veredicto"] == "compatible con un efecto causal", r["fallan"]


def test_si_sacan_lo_que_sobraba_no_declara_efecto():
    r = g.analizar_resultado(g.armar_casos(_simulado(0.0)), "gasto_resto", 100)
    assert r["sin_ajustar"]["ic95"][0] > 0   # el dato crudo sí engaña
    assert abs(r["efecto"]["perdida"]) < 0.1
    assert r["veredicto"] == "no concluyente"


def test_detecta_que_ya_venian_gastando_menos():
    r = g.analizar_resultado(g.armar_casos(_simulado(0.5, adelanto=0.4)), "gasto_resto", 100)
    assert "control_falso" in r["fallan"]


def test_exploratorio_separa_lo_que_ya_pasaba():
    """Recorte que no llega al gasto, en programas que ya gastaban menos desde
    tres meses antes y volvieron a lo normal: antes > 0, después ~ 0."""
    r = g.exploratorio(g.armar_casos(_simulado(0.0, adelanto=0.4)))
    assert r["antes"]["perdida"] == pytest.approx(0.4 / 3, abs=0.04)
    assert abs(r["despues"]["perdida"]) < 0.03
    sin_adelanto = g.exploratorio(g.armar_casos(_simulado(0.5)))
    assert abs(sin_adelanto["antes"]["perdida"]) < 0.03
    assert sin_adelanto["cambio_tres_meses"]["ic95"][0] > 0


def test_cobertura_del_intervalo():
    """Sin recortes futuros entre los comparables, el IC contiene el valor real.
    Con ellos (estimación principal) el efecto sale algo menor: 0,46 por 0,50."""
    ok = []
    for s in range(60):
        a, b = g.estimar(g.sin_recortes_futuros(g.armar_casos(_simulado(0.5, n=300, semilla=s))), "gasto_resto")["ic95"]
        ok.append(a < 0.5 < b)
    assert np.mean(ok) >= 0.85
