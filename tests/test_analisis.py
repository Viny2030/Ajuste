"""Tests de Q1, Q3, Q4, Q5 y Q7 de analisis.py: cada modificación se suma una sola vez y los
montos quedan en pesos. Sin red."""
import sys
from pathlib import Path

import pytest
from sqlalchemy import create_engine, text

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import analisis  # noqa: E402


@pytest.fixture
def base(monkeypatch):
    motor = create_engine("sqlite://")
    with motor.begin() as c:
        c.execute(text("CREATE TABLE presupuesto_base (ejercicio INT, jurisdiccion_id TEXT, jurisdiccion_desc TEXT,"
                       " monto_original REAL, monto_vigente REAL)"))
        c.execute(text("CREATE TABLE modificaciones (norma_id TEXT, fecha_boletin TEXT, jurisdiccion_id TEXT,"
                       " aumento REAL, reduccion REAL, monto_neto REAL)"))
        # tres partidas por jurisdicción y año: con el error, todo salía multiplicado
        for anio in (2023, 2024):
            for jur, desc in (("1", "Legislativo"), ("80", "Salud")):
                for _ in range(3):
                    c.execute(text("INSERT INTO presupuesto_base VALUES (:a, :j, :d, 100, 150)"),
                              {"a": anio, "j": jur, "d": desc})
        for fila in (("DA-1-2023", "2023-12-28 00:00:00", "80", 5, 0), ("DA-2-2024", "2024-03-01 00:00:00", "80", 0, 30),
                     ("DA-2-2024", "2024-03-01 00:00:00", "80", 10, 0), ("DA-2-2024", "2024-03-01 00:00:00", "01", 7, 0),
                     ("DA-2-2024", "2024-03-01 00:00:00", None, 999, 999)):
            c.execute(text("INSERT INTO modificaciones VALUES (:n, :f, :j, :a, :r, :t)"),
                      dict(zip("nfjart", (*fila, fila[3] - fila[4]))))
    monkeypatch.setattr(analisis, "engine", motor)


def test_q1_suma_cada_modificacion_una_vez(base):
    d = analisis.q1_recortes_por_jurisdiccion().set_index("jurisdiccion_id")
    assert d.loc["80", ["cant_normas", "cant_partidas", "total_reduccion", "total_aumento", "neto"]].tolist() == [2, 3, 30, 15, -15]
    assert d.loc["1", ["jurisdiccion", "total_aumento"]].tolist() == ["Legislativo", 7]  # '01' en las DA
    assert len(d) == 2


def test_q3_en_pesos_y_por_ejercicio(base):
    d = analisis.q3_original_vs_modificado().set_index(["ejercicio", "jurisdiccion_id"])
    columnas = ["presupuesto_original", "presupuesto_vigente", "reduccion_da", "aumento_da"]
    assert d.loc[(2023, "80"), columnas].tolist() == [300, 450, 0, 5]
    assert d.loc[(2024, "80"), columnas].tolist() == [300, 450, 30, 10]
    assert d.loc[(2024, "1"), columnas].tolist() == [300, 450, 0, 7]
    assert d.loc[(2024, "80"), "var_pct"] == pytest.approx(-6.7)
    assert len(d) == 4


@pytest.fixture
def base_jgm(monkeypatch):
    """Jefatura (25) en 2026 más DA de otros años; con id de partida y programa."""
    motor = create_engine("sqlite://")
    with motor.begin() as c:
        c.execute(text("CREATE TABLE presupuesto_base (id INT, ejercicio INT, jurisdiccion_id TEXT, jurisdiccion_desc TEXT,"
                       " entidad_id TEXT, entidad_desc TEXT, programa_id TEXT, programa_desc TEXT, inciso_id TEXT,"
                       " inciso_desc TEXT, monto_original REAL, monto_vigente REAL)"))
        c.execute(text("CREATE TABLE modificaciones (norma_id TEXT, fecha_boletin TEXT, jurisdiccion_id TEXT,"
                       " programa_id TEXT, partida_id INT, aumento REAL, reduccion REAL, monto_neto REAL)"))
        for i, anio in enumerate((2024, 2026, 2026, 2026)):
            c.execute(text("INSERT INTO presupuesto_base VALUES (:i, :a, '25', 'JGM', '103', 'CONICET', '16', 'Ciencia',"
                           " '1', 'Personal', 2000000, 3000000)"), {"i": i, "a": anio})
        for fila in (("DA-1-2024", "2024-03-01 00:00:00", 0, 800, 0), ("DA-2-2024", "2024-03-01 00:00:00", None, 0, 400),
                     ("DA-3-2026", "2026-05-01 00:00:00", 1, 0, 600000)):
            c.execute(text("INSERT INTO modificaciones VALUES (:n, :f, '25', '16', :p, :a, :r, :t)"),
                      dict(zip("nfpart", (*fila, fila[3] - fila[4]))))
    monkeypatch.setattr(analisis, "engine", motor)
    # precios x1 y TC 100 en 2024; precios x4 y TC 1000 en 2026
    monkeypatch.setattr(analisis, "_cargar_macro", lambda: (
        {"2024-03-01": 100.0, "2026-05-01": 1000.0}, {"2024-03-31": 1.0, "2026-05-31": 4.0}))


def test_q4_en_millones(base_jgm):
    d = analisis.q4_ejecucion_2026_jgm()
    assert d[["presupuestado_mm", "vigente_mm", "variacion_mm", "var_pct"]].iloc[0].tolist() == [6, 9, 3, 50]


def test_q5_solo_da_de_2026_contra_el_presupuesto_en_pesos(base_jgm):
    d = analisis.q5_recortes_jgm_por_entidad()
    assert d["entidad"].tolist() == ["CONICET"]
    assert d[["total_reduccion", "presup_original_2026", "recorte_pct_2026"]].iloc[0].tolist() == [600000, 6000000, 10]


def test_q7_suma_una_vez_y_con_los_valores_de_cada_fecha(base_jgm, capsys):
    d = analisis.q7_ajuste_real().iloc[0]
    assert (d["jur_desc"], d["neto"]) == ("JGM", 400 - 600000)
    assert d["neto_cte"] == pytest.approx(400 / 1 - 600000 / 4)
    assert d["neto_usd"] == pytest.approx(400 / 100 - 600000 / 1000)
    salida = capsys.readouterr().out
    assert "Ciencia" in salida
    assert salida.count("No usar como dato") == 1  # sueldos; obras no tiene datos acá


def test_q7_sin_tipo_de_cambio_no_inventa_dolares(base_jgm, monkeypatch):
    monkeypatch.setattr(analisis, "_cargar_macro", lambda: ({"2024-03-01": 100.0}, {"2024-03-31": 1.0}))
    d = analisis.q7_ajuste_real()
    assert d["neto_usd"].isna().all() and d["neto_cte"].notna().all()
