"""
causal/descomposicion.py
¿El recorte real lo hicieron los decretos o la inflación?

Para el crédito no hace falta estimar nada: el crédito vigente es, por
contabilidad, el original más las normas que lo modificaron. La variación real
entre dos años se parte en tres sumandos exactos, en pesos del año base:

    vigente1/p - vigente0  =  vigente0 * (1/p - 1)          inflación
                            + (original1 - vigente0) / p    punto de partida (ley o prórroga)
                            + (vigente1 - original1) / p    normas durante el año

con p = precios promedio del año 1 / precios promedio del año 0.

Categoría: objeto del gasto (inciso.principal). Es la única clasificación que no
cambió entre 2023 y 2026; por jurisdicción o programa, una reorganización de
ministerios parece un recorte.
"""
import pandas as pd

CLAVES = ["objeto", "descripcion"]


def inflacion_anual(macro: pd.DataFrame) -> pd.DataFrame:
    """Nivel promedio de precios y meses disponibles por año, desde la serie de
    variación mensual del IPC (data/seeds/macro_indices.csv)."""
    ipc = macro[macro["indicador"] == "IPC_variacion_mensual"].sort_values("fecha")
    nivel = (1 + ipc["valor"].astype(float) / 100).cumprod()
    return nivel.groupby(ipc["fecha"].str[:4].astype(int)).agg(nivel="mean", meses="size")


def descomponer(credito: pd.DataFrame, anio0: int, anio1: int, p: float) -> pd.DataFrame:
    """Una fila por objeto del gasto. credito: ejercicio, objeto, descripcion,
    original, vigente (pesos nominales)."""
    a = credito[credito["ejercicio"] == anio0].groupby("objeto")["vigente"].sum().rename("base")
    b = credito[credito["ejercicio"] == anio1].groupby("objeto")[["original", "vigente"]].sum()
    d = pd.concat([a, b], axis=1).fillna(0.0)
    d["inflacion"] = d["base"] * (1 / p - 1)
    d["punto_de_partida"] = (d["original"] - d["base"]) / p
    d["normas"] = (d["vigente"] - d["original"]) / p
    d["variacion_real"] = d["vigente"] / p - d["base"]
    # mismo criterio que /api/v1/analisis/licuacion: recorte nominal es lo que
    # el crédito bajó en pesos; licuación, lo que perdió por no actualizarse
    cae = d["variacion_real"] < 0
    d["recorte_nominal"] = (d["vigente"] - d["base"]).clip(upper=0).where(cae, 0.0)
    d["licuacion"] = (d["variacion_real"] - d["recorte_nominal"]).where(cae, 0.0)
    nombres = credito.drop_duplicates("objeto").set_index("objeto")["descripcion"]
    return d.reset_index().assign(descripcion=lambda x: x["objeto"].map(nombres))


def resumir(d: pd.DataFrame) -> dict:
    """Totales en pesos del año base y como % del crédito de ese año."""
    base = d["base"].sum()
    partes = ["inflacion", "punto_de_partida", "normas", "variacion_real"]
    cae = d[d["variacion_real"] < 0]
    perdida = cae["variacion_real"].sum()
    return {
        "base": float(base),
        "pesos_base": {k: float(d[k].sum()) for k in partes},
        "pct_base": {k: float(100 * d[k].sum() / base) for k in partes},
        "objetos": len(d), "objetos_que_caen": len(cae),
        "objetos_con_recorte_nominal": int((cae["recorte_nominal"] < 0).sum()),
        "pct_de_la_caida_por_licuacion": float(100 * cae["licuacion"].sum() / perdida) if perdida else None,
        "inflacion_compensada_pct": float(-100 * (d["punto_de_partida"].sum() + d["normas"].sum())
                                          / d["inflacion"].sum()) if d["inflacion"].sum() else None,
    }


def contrastar_normas(credito: pd.DataFrame, modificaciones: pd.DataFrame) -> list:
    """Aumentos y reducciones leídos de los anexos de las DA contra el cambio
    oficial (vigente - original de MECON). Son fuentes independientes.
    modificaciones: ejercicio, aumento, reduccion."""
    oficial = credito.groupby("ejercicio")[["original", "vigente"]].sum()
    da = modificaciones.groupby("ejercicio")[["aumento", "reduccion"]].sum()
    filas = []
    for anio in sorted(set(oficial.index) & set(da.index)):
        cambio = oficial.loc[anio, "vigente"] - oficial.loc[anio, "original"]
        neto = da.loc[anio, "aumento"] - da.loc[anio, "reduccion"]
        filas.append({"ejercicio": int(anio), "aumento_da": float(da.loc[anio, "aumento"]),
                      "reduccion_da": float(da.loc[anio, "reduccion"]), "neto_da": float(neto),
                      "cambio_oficial": float(cambio),
                      "cobertura_pct": float(100 * neto / cambio) if cambio else None})
    return filas
