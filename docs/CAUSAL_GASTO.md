# Cuando a un programa le bajan el crédito, ¿gasta menos?

Corrida del 2026-12-19 sobre el crédito mensual de MECON, 2022 a 2025. Hipótesis y
reglas, escritas antes: `CAUSAL_GASTO_PREREGISTRO.md`. Números completos:
`data/causal/gasto.json`. Es la segunda parte de `CAUSAL_AJUSTE.md`.

## Resultado

**Los programas recortados gastan menos después, pero más de la mitad de esa
diferencia ya existía antes del recorte.** Según la regla fijada, no se puede
atribuir el efecto al recorte: "no concluyente".

436 recortes (mediana: 9% del crédito) contra 8.139 comparaciones del mismo mes.
Puntos de gasto perdidos por cada punto de crédito recortado:

| | Sin ajustar | Ajustado (IC 95%) | Sin comparables recortados después |
|---|---|---|---|
| G1: resto del año | 0,99 | 0,74 (0,53 a 0,95) | 0,90 (0,67 a 1,13) |
| G2: tres meses siguientes | 0,35 | 0,25 (0,18 a 0,32) | 0,30 (0,23 a 0,38) |
| **Control falso: tres meses anteriores** | — | **0,24 (0,18 a 0,29)** | — |

El control falso tenía que dar cero: un recorte no puede bajar el gasto de los
meses anteriores. Da 0,24, así que falla. Las demás pruebas pasan: sorteo
(p = 0,001), y el signo no cambia al sacar ningún año ni ninguna jurisdicción.

Leído solo, el 0,74 diría que tres cuartos de cada recorte llegan al gasto. Está
inflado por lo que ya venía pasando.

## Cuánto ya venía de antes (exploratorio)

Decidido **después** de ver que el control falso fallaba. Mismos casos en todas las
filas (266 recortes), en puntos de gasto por mes y por punto recortado:

| | Diferencia (IC 95%) |
|---|---|
| Tres meses antes | 0,076 (0,057 a 0,094) |
| Tres meses después | 0,120 (0,095 a 0,145) |
| Cambio a tres meses | 0,044 (0,016 a 0,073) |
| Cambio en el resto del año | 0,061 (0,029 a 0,093) |

Cerca del 60% de la diferencia de los tres meses siguientes ya estaba. El resto
aparece después del recorte. Puede ser efecto del recorte, o un programa que el
organismo ya había decidido achicar y que seguía cayendo: con estos datos no se
distinguen.

## Qué se puede decir

- Los recortes **no caen al azar**: van a programas que vienen gastando poco. Al
  momento del recorte habían usado el 21% de su crédito, contra 33% los demás.
- **No todo lo recortado sobraba, ni todo fue gasto que se perdió.** Las dos
  lecturas extremas quedan mal.
- Usar "crédito recortado" como si fuera "gasto recortado" exagera.

## Grafo

```mermaid
graph LR
  ritmo[ritmo]
  programa[programa]
  prioridad(prioridad):::latente
  plan_cancelado(plan_cancelado):::latente
  caja(caja):::latente
  recorte[recorte]
  gasto[gasto]
  ritmo --> recorte
  ritmo --> gasto
  programa --> recorte
  programa --> gasto
  programa --> ritmo
  prioridad -.-> recorte
  prioridad -.-> gasto
  plan_cancelado -.-> recorte
  plan_cancelado -.-> gasto
  caja -.-> ritmo
  caja -.-> gasto
  recorte --> gasto
  classDef latente stroke-dasharray: 5 5
  style recorte stroke-width:3px
  style gasto stroke-width:3px
```

Punteado: no observado. Controlar el ritmo de ejecución y el tipo de programa no
alcanza: quedan abiertos la prioridad política y los planes ya cancelados. El
control falso muestra que pesan.

## Alcance

- El cambio de crédito es el oficial de MECON y junta todas las normas (DA, DNU,
  leyes, resoluciones). No dice cuál fue.
- El gasto es el devengado. No incluye el servicio de la deuda.
- Quedan fuera las bajas de más de 90%, que suelen ser programas que se mudaron de
  ministerio. Una mudanza parcial puede contarse como recorte.
- Cuenta el primer recorte del año de cada programa. Los posteriores quedan dentro
  del efecto del resto del año.
- Cada programa pesa igual, sin importar su tamaño.

## Cómo repetirlo

Bajar a una carpeta los `credito-mensual-{año}.zip` de 2022 a 2025 (la dirección
está en el script) y correr:

```
python -m scripts.estimar_efecto_gasto CARPETA
```
