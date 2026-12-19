# ¿El recorte real lo hicieron los decretos o la inflación?

Corrida del 2026-12-19 sobre la base local (crédito oficial de MECON, con 2026 al
20/10). Números completos: `data/causal/ajuste.json`.

## Respuesta

**La inflación. Las normas, en el total, no recortaron: aumentaron el crédito en
pesos, pero menos de lo que subieron los precios.**

Porcentajes sobre el crédito vigente del año anterior:

| | 2023 → 2024 | 2024 → 2025 |
|---|---|---|
| Precios promedio | x 3,20 | x 1,42 |
| Inflación, con el crédito congelado | -68,7% | -29,5% |
| Punto de partida (prórroga del presupuesto) | -0,1% | -1,1% |
| Normas durante el año | **+43,2%** | **+24,9%** |
| **Variación real del crédito** | **-25,6%** | **-5,7%** |
| Parte de la inflación compensada | 63% | 81% |

Sin el servicio de la deuda da casi lo mismo: -25,3% y -4,6%.

Que el recorte venga "de la inflación" no lo vuelve involuntario. Prorrogar el
presupuesto en pesos y decidir cuánto actualizarlo también es una decisión; esta
cuenta no distingue intención.

## ¿Nunca hubo recortes en pesos?

Sí los hubo, en partidas puntuales. De cada $100 de caída real, cuánto se debe a
no actualizar (licuación) y no a bajar el monto en pesos:

| | 2023 → 2024 | 2024 → 2025 |
|---|---|---|
| Por objeto del gasto (máximo) | 98 | 87 |
| Abierto por programa (mínimo) | 66 | 51 |

El valor real está entre los dos. Por objeto se compensan recortes de un programa
con aumentos de otro. Por programa, todo programa que cambió de nombre cuenta como
recorte, y en 2024 se reorganizaron los ministerios.

## Contraste con las Decisiones Administrativas

La suma de los montos leídos de los anexos de las DA, contra el cambio oficial
(vigente menos original, de MECON). Son dos fuentes independientes:

| Año | Aumentos | Reducciones | Neto DA | Cambio oficial | Cobertura |
|---|---|---|---|---|---|
| 2024 | 57,6 | 3,5 | +54,1 | +55,8 | 97% |
| 2025 | 41,2 | 7,2 | +33,9 | +34,0 | 100% |

En billones de pesos corrientes. No sirve para 2023 (la base tiene una sola DA de
ese año) ni para 2026 (tiene una DA con montos y ninguno de los DNU).

## Grafo

```mermaid
graph LR
  ipc[Inflación] --> real[Crédito real]
  base[Crédito del año anterior] --> original[Crédito original]
  ley[Ley o prórroga] --> original
  original ==> vigente[Crédito vigente]
  normas[DA y DNU] ==> vigente
  vigente ==> real
  ipc --> normas
  recaudacion(Recaudación y meta fiscal):::latente -.-> normas
  recaudacion -.-> ley
  ipc --> recaudacion
  subejecucion(Subejecución prevista):::latente -.-> normas
  vigente --> devengado[Gasto devengado]
  subejecucion -.-> devengado
  classDef latente stroke-dasharray: 5 5
```

Las flechas gruesas son identidades contables, no efectos a estimar: por eso esta
parte se descompone y no lleva intervalos. Punteado: no observado en la base.

Las normas dependen de la inflación: con menos inflación tampoco habría habido
tantos aumentos. La descomposición dice cómo se formó el resultado, no qué habría
pasado sin alguna de las dos.

## Lo que falta: el efecto sobre el gasto

La pregunta causal de verdad es otra: **cuando una DA le baja el crédito a un
programa, ¿ese programa gasta menos, o le sacaron lo que igual no iba a usar?**
(flecha de vigente a devengado, confundida por la subejecución prevista).

La base no tiene el gasto devengado por mes. MECON lo publica en
`credito-mensual-{año}.zip`, el mismo sitio de donde ya sale el crédito anual.

## Alcance

- Es crédito (autorización para gastar), no gasto ejecutado.
- Precios promedio de cada año, como el resto del sitio. Los meses de alta
  inflación pesan igual que los demás aunque el gasto no sea parejo.
- 2025 → 2026 está en el JSON marcado como parcial: faltan meses de precios y de
  normas. No se interpreta.
- Complementa a `/api/v1/analisis/licuacion`, que separa recorte nominal y
  licuación por jurisdicción. Acá se agrega qué parte hizo cada instrumento y se
  usa una clasificación que no cambió con las reorganizaciones.

## Errores encontrados en `analisis.py` (no se modificó)

- **Q1** une `modificaciones` con todas las partidas de la jurisdicción y suma
  cada modificación miles de veces. La reducción total da unos 178.000 billones;
  la suma directa es 13,5. Se ve en `data/analisis/q1_recortes_jurisdiccion_20260515.csv`.
- **Q3** multiplica por 1.000.000 los ejercicios 2024 a 2026, que en la base ya
  están en pesos: el vigente 2024 da 96 millones de billones en vez de 96.

El sitio no usa ese archivo.

## Cómo repetirlo

```
python -m scripts.descomponer_ajuste
```
