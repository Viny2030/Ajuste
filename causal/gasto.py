"""
causal/gasto.py
Efecto de bajarle el crédito a un programa sobre lo que gasta en el resto del
año. Hipótesis y regla de decisión: docs/CAUSAL_GASTO_PREREGISTRO.md.

La fuente es el crédito mensual de MECON: cada fila trae el CAMBIO del crédito
vigente y el gasto devengado de ese mes, en millones de pesos.
"""
import zipfile

import numpy as np
import pandas as pd

PROGRAMA = ["ejercicio", "jurisdiccion_id", "entidad_id", "programa_id"]
MESES = range(1, 13)
MESES_RECORTE = range(3, 11)
RECORTE_MINIMO, RECORTE_MAXIMO = 0.02, 0.90
CAMBIO_NULO = 0.005
MESES_CORTO = 3
P_MAXIMO = 0.05 / 2          # dos hipótesis
Z95 = 1.96
CONTROLES = ["ritmo", "log_credito", "pct_personal", "aumento_previo"]

COLUMNAS = {"ejercicio_presupuestario": "ejercicio", "impacto_presupuestario_mes": "mes",
            "jurisdiccion_id": "jurisdiccion_id", "entidad_id": "entidad_id", "programa_id": "programa_id",
            "inciso_id": "inciso_id", "credito_vigente": "vigente", "credito_devengado": "devengado"}

NODOS = {
    "ritmo": (True, "Ritmo de ejecución hasta el mes anterior"),
    "programa": (True, "Tamaño, composición y época del año"),
    "prioridad": (False, "Importancia política del programa"),
    "plan_cancelado": (False, "El organismo ya decidió no hacer esa tarea"),
    "caja": (False, "Cuotas de pago que fija Hacienda"),
    "recorte": (True, "Baja del crédito vigente (tratamiento)"),
    "gasto": (True, "Gasto devengado posterior (resultado)"),
}
ARISTAS = {
    ("ritmo", "recorte"): "Se le saca al que viene gastando poco",
    ("ritmo", "gasto"): "El que viene gastando poco sigue así",
    ("programa", "recorte"): "Los sueldos casi no se recortan",
    ("programa", "gasto"): "Cada tipo de gasto tiene su calendario",
    ("programa", "ritmo"): "Idem",
    ("prioridad", "recorte"): "Se recorta lo menos prioritario",
    ("prioridad", "gasto"): "Se demora lo menos prioritario, con o sin recorte",
    ("plan_cancelado", "recorte"): "Se libera el crédito de lo que no se va a hacer",
    ("plan_cancelado", "gasto"): "Lo que no se hace no se gasta, con o sin recorte",
    ("caja", "ritmo"): "La cuota limita el gasto",
    ("caja", "gasto"): "La cuota limita el gasto, con o sin recorte",
    ("recorte", "gasto"): "Sin crédito no se puede comprometer gasto",
}


def leer_mensual(ruta) -> pd.DataFrame:
    """ZIP credito-mensual-{año} de MECON, sin el servicio de la deuda."""
    with zipfile.ZipFile(ruta) as z:
        nombre = next(n for n in z.namelist() if n.endswith(".csv"))
        with z.open(nombre) as f:
            d = pd.read_csv(f, dtype=str, usecols=list(COLUMNAS)).rename(columns=COLUMNAS)
    d = d[d["inciso_id"] != "7"].copy()
    for c in ("vigente", "devengado"):
        d[c] = pd.to_numeric(d[c].str.replace(",", "."))
    return d.astype({"ejercicio": int, "mes": int})


def _ancho(d: pd.DataFrame, valor: str, indice=None) -> pd.DataFrame:
    tabla = d.pivot_table(index=PROGRAMA, columns="mes", values=valor, aggfunc="sum", fill_value=0.0)
    tabla = tabla.reindex(columns=MESES, fill_value=0.0)
    return tabla if indice is None else tabla.reindex(indice, fill_value=0.0)


def armar_casos(mensual: pd.DataFrame) -> pd.DataFrame:
    """Una fila por programa y mes en que fue recortado o sirve de comparación."""
    cambio = _ancho(mensual, "vigente")
    gasto = _ancho(mensual, "devengado", cambio.index)
    personal = _ancho(mensual[mensual["inciso_id"] == "1"], "vigente", cambio.index).cumsum(axis=1)
    credito, gastado = cambio.cumsum(axis=1), gasto.cumsum(axis=1)
    relativo = (cambio / credito.shift(axis=1).where(credito.shift(axis=1) > 0)).fillna(0.0)
    relativo[1] = 0.0

    partes = []
    for m in MESES_RECORTE:
        previo = credito[m - 1]
        ya_recortado = (relativo.loc[:, 2:m - 1] <= -RECORTE_MINIMO).any(axis=1)
        x = relativo[m]
        recortado = x.between(-RECORTE_MAXIMO, -RECORTE_MINIMO)
        elegible = (previo > 0) & ~ya_recortado & (recortado | (x.abs() < CAMBIO_NULO))
        c = pd.DataFrame({
            "mes": m, "recorte": (-x).where(recortado, 0.0), "recortado": recortado.astype(float),
            "ritmo": gastado[m - 1] / previo, "log_credito": np.log(previo.where(previo > 0)),
            "pct_personal": (personal[m - 1] / previo).clip(0, 1),
            "aumento_previo": credito[m - 1] / credito[1].where(credito[1] > 0) - 1,
            "gasto_resto": gasto.loc[:, m:12].sum(axis=1) / previo,
            "gasto_corto": gasto.loc[:, m + 1:m + MESES_CORTO].sum(axis=1) / previo if m + MESES_CORTO <= 12 else np.nan,
            "gasto_anterior": gasto.loc[:, m - MESES_CORTO:m - 1].sum(axis=1) / previo if m > MESES_CORTO + 1 else np.nan,
            "ritmo_anterior": gastado[m - MESES_CORTO - 1] / previo if m > MESES_CORTO + 1 else np.nan,
            "ejecucion_final": gastado[12] / credito[12].where(credito[12] > 0),
        })[elegible]
        partes.append(c)
    d = pd.concat(partes).reset_index()
    # un programa creado en el año no tiene aumento definido; sin gasto ni
    # crédito inicial comparable no aporta
    d["aumento_previo"] = d["aumento_previo"].clip(-1, 5)
    for c in ("gasto_resto", "gasto_corto", "gasto_anterior"):
        d[c] = d[c].clip(upper=d.groupby("ejercicio")[c].transform(lambda s: s.quantile(0.99)))
    d["cohorte"] = d["ejercicio"].astype(str) + "-" + d["mes"].astype(str)
    d["estrato"] = _estrato(d, "ritmo")
    d["programa"] = d["jurisdiccion_id"] + "|" + d["entidad_id"] + "|" + d["programa_id"]
    return d


def _estrato(d: pd.DataFrame, columna: str) -> pd.Series:
    """Mismo mes y mismo quintil de ritmo de ejecución."""
    quintil = np.ceil(d.groupby("cohorte")[columna].rank(pct=True) * 5)
    return (d["cohorte"] + "|" + quintil.astype(str)).where(d[columna].notna())


def sin_recortes_futuros(d: pd.DataFrame) -> pd.DataFrame:
    """Saca de la comparación a los programas que fueron recortados más adelante
    en el mismo año."""
    clave = d["ejercicio"].astype(str) + "|" + d["programa"]
    return d[(d["recortado"] == 1) | ~clave.isin(clave[d["recortado"] == 1])]


def _centrar(m: np.ndarray, g: np.ndarray) -> np.ndarray:
    n = np.bincount(g)
    return m - np.column_stack([np.bincount(g, weights=c) / n for c in m.T])[g]


def _preparar(d: pd.DataFrame, y: str, t: str, controles: list, estrato: str) -> tuple:
    """Residuos de y y de t dentro de estratos (Frisch-Waugh-Lovell)."""
    d = d.dropna(subset=[y, t, estrato, *controles])
    g = pd.factorize(d[estrato])[0]
    m = _centrar(d[[y, t, *controles]].to_numpy(float), g)
    x = m[:, 2:]
    quitar = lambda v: v - x @ np.linalg.lstsq(x, v, rcond=None)[0]  # noqa: E731
    return d, g, x, quitar(m[:, 0]), quitar(m[:, 1])


def estimar(d: pd.DataFrame, y: str, t: str = "recorte", controles: list = CONTROLES, estrato: str = "estrato") -> dict:
    """Puntos de gasto que se PIERDEN por punto de crédito recortado (signo
    cambiado: positivo es menos gasto), con errores agrupados por programa."""
    d, _, _, yr, tr = _preparar(d, y, t, controles, estrato)
    stt = tr @ tr
    b = (tr @ yr) / stt
    c = pd.factorize(d["programa"])[0]
    n = c.max() + 1
    ee = np.sqrt((np.bincount(c, weights=tr * (yr - b * tr)) ** 2).sum() * n / (n - 1)) / stt
    return {"casos": len(d), "recortados": int(d["recortado"].sum()), "programas": int(n),
            "perdida": float(-b), "error_estandar": float(ee), "ic95": [float(-b - Z95 * ee), float(-b + Z95 * ee)]}


def sortear(d: pd.DataFrame, y: str, repeticiones: int = 1000, semilla: int = 42) -> dict:
    """Reparte los recortes al azar entre los programas del mismo estrato."""
    d, g, x, yr, tr = _preparar(d, y, "recorte", CONTROLES, "estrato")
    observado = (tr @ yr) / (tr @ tr)
    orden = np.argsort(g, kind="stable")
    g, x, yr, t = g[orden], x[orden], yr[orden], d["recorte"].to_numpy(float)[orden]
    inversa = np.linalg.pinv(x)
    azar = np.random.default_rng(semilla)
    nulos = np.empty(repeticiones)
    for i in range(repeticiones):
        s = _centrar(t[np.lexsort((azar.random(len(g)), g))][:, None], g)[:, 0]
        s = s - x @ (inversa @ s)
        nulos[i] = (s @ yr) / (s @ s)
    return {"repeticiones": repeticiones, "semilla": semilla, "media_nula": float(-nulos.mean()),
            "p": float((1 + (np.abs(nulos) >= abs(observado)).sum()) / (1 + repeticiones))}


def analizar_resultado(d: pd.DataFrame, y: str, repeticiones: int = 1000) -> dict:
    r = {"sin_ajustar": estimar(d, y, controles=[], estrato="cohorte"), "efecto": estimar(d, y),
         "sin_recortes_futuros": estimar(sin_recortes_futuros(d), y), "sorteo": sortear(d, y, repeticiones)}
    previo = d.assign(estrato=_estrato(d, "ritmo_anterior"))
    r["control_falso"] = estimar(previo, "gasto_anterior",
                                 controles=["ritmo_anterior", *[c for c in CONTROLES if c != "ritmo"]])
    for nombre, columna in (("sin_un_anio", "ejercicio"), ("sin_una_jurisdiccion", "jurisdiccion_id")):
        valores = [estimar(d[d[columna] != v], y)["perdida"]
                   for v in d[columna].unique() if d[columna].nunique() > 1] or [r["efecto"]["perdida"]]
        r[nombre] = [min(valores), max(valores)]
    falso = r["control_falso"]["ic95"]
    cumple = {"ic_principal": r["efecto"]["ic95"][0] > 0, "sorteo": r["sorteo"]["p"] < P_MAXIMO,
              "control_falso": falso[0] <= 0 <= falso[1],
              "sin_un_anio": r["sin_un_anio"][0] > 0, "sin_una_jurisdiccion": r["sin_una_jurisdiccion"][0] > 0}
    r["cumple"] = {k: bool(v) for k, v in cumple.items()}
    r["fallan"] = [k for k, ok in cumple.items() if not ok]
    r["veredicto"] = "no concluyente" if r["fallan"] else "compatible con un efecto causal"
    return r


def exploratorio(d: pd.DataFrame) -> dict:
    """Decidido DESPUÉS de ver que el control falso fallaba: cuánto CAMBIA el
    gasto mensual con el recorte, descontando lo que el programa ya gastaba de
    menos. Mismos casos en las tres filas; todo en puntos por mes."""
    d = d.assign(estrato=_estrato(d, "ritmo_anterior"), antes=d["gasto_anterior"] / MESES_CORTO,
                 despues=d["gasto_corto"] / MESES_CORTO, resto=d["gasto_resto"] / (13 - d["mes"]))
    d = d.dropna(subset=["antes", "despues"])
    d["cambio_tres_meses"], d["cambio_resto_del_anio"] = d["despues"] - d["antes"], d["resto"] - d["antes"]
    controles = ["ritmo_anterior", *[c for c in CONTROLES if c != "ritmo"]]
    return {y: estimar(d, y, controles=controles)
            for y in ("antes", "despues", "cambio_tres_meses", "cambio_resto_del_anio")}


def analizar(mensual: pd.DataFrame, repeticiones: int = 1000) -> dict:
    d = armar_casos(mensual)
    rec, comp = d[d["recortado"] == 1], d[d["recortado"] == 0]
    return {
        "dag": {"nodos": [{"id": n, "observado": o, "descripcion": t} for n, (o, t) in NODOS.items()],
                "aristas": [{"origen": a, "destino": b, "motivo": m} for (a, b), m in ARISTAS.items()]},
        "muestra": {"anios": sorted(int(a) for a in d["ejercicio"].unique()), "recortes": len(rec),
                    "comparaciones": len(comp), "recorte_mediano": float(rec["recorte"].median()),
                    "ritmo_mediano": {"recortados": float(rec["ritmo"].median()), "comparables": float(comp["ritmo"].median())},
                    "ejecucion_final_mediana": {"recortados": float(rec["ejecucion_final"].median()),
                                                "comparables": float(comp["ejecucion_final"].median())}},
        "G1_resto_del_anio": analizar_resultado(d, "gasto_resto", repeticiones),
        "G2_tres_meses": analizar_resultado(d, "gasto_corto", repeticiones),
        "exploratorio_por_mes": exploratorio(d),
    }
