from app.core import deflactor as d


def test_variaciones_mensuales_desde_el_indice():
    v = d._variaciones([["2022-12-01", 100.0], ["2023-01-01", 106.0], ["2023-02-01", 112.36]])
    assert list(v) == ["2023-01", "2023-02"]
    assert round(v["2023-02"], 2) == 6.0


def test_comparar_marca_la_diferencia():
    c = d.comparar({"2023-01": 6.0, "2023-02": 6.6}, {"2023-01": 6.03, "2023-02": 6.62})
    assert c["coincide"] and c["meses_comparados"] == 2
    c = d.comparar({"2023-01": 6.0}, {"2023-01": 7.0})
    assert not c["coincide"] and c["mes_diferencia_maxima"] == "2023-01"
    assert d.comparar(None, {"2023-01": 1.0}) is None


def test_si_falla_el_bcra_usa_el_indec(monkeypatch):
    monkeypatch.setitem(d._cache, "datos", None)
    monkeypatch.setattr(d, "_desde_bcra", lambda: (None, None))
    monkeypatch.setattr(d, "_desde_series", lambda: {"2023-01": 6.0})
    assert d._cargar()["fuente_ipc"].startswith("INDEC")
    d._cache.update(t=0.0, datos=None)
