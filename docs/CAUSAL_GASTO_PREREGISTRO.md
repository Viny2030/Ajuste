# Preregistro: cuando a un programa le bajan el crédito, ¿gasta menos?

Escrito el 2026-12-19, antes de calcular ningún efecto. Hasta acá solo se
contaron recortes y programas comparables por mes; no se miró el gasto posterior.

## Pregunta

Cuando una norma le baja el crédito a un programa, ¿ese programa gasta menos en
lo que queda del año, o le sacaron lo que igual no iba a usar?

## Datos

Crédito mensual de MECON (Presupuesto Abierto), ejercicios 2022 a 2025. El cambio
del crédito vigente de cada mes es oficial y recoge todas las normas, no solo las
DA. 2026 queda fuera: no terminó. Se excluye el servicio de la deuda (inciso 7).

Unidad: programa (jurisdicción, entidad y programa) en un ejercicio.

## Comparación

Mes a mes, de marzo a octubre:

- **Recortados:** primer mes del año en que el crédito baja entre 2% y 90%. Más
  de 90% suele ser un programa que se mudó de ministerio y queda fuera.
- **Comparables:** programas sin recortes hasta ese mes y con cambio menor a 0,5%
  en ese mes. Lo que les pase después no los excluye. (Agregado antes de correr:
  con datos simulados esto achica el efecto, 0,46 por un valor real de 0,50,
  porque algunos comparables son recortados más adelante. Se mantiene por ser el
  criterio prudente y se informa también la versión sin esos programas.)

El confusor principal es el ritmo de ejecución: al que viene gastando poco le
sacan crédito, y también iba a gastar menos. Se observa, así que se compara
dentro del mismo mes y del mismo quintil de ritmo (gasto acumulado sobre crédito,
hasta el mes anterior), controlando además el ritmo, el tamaño del programa, el %
de gasto en personal y cuánto había aumentado su crédito en el año.

## Hipótesis

Resultado: gasto devengado sobre el crédito previo al recorte. Tratamiento: puntos
de crédito recortados. El coeficiente es **cuántos puntos de gasto se pierden por
cada punto de crédito recortado**: 0 es que sacaron lo que sobraba, 1 es que el
recorte llegó entero al gasto.

- **G1 (principal)**: gasto desde el mes del recorte hasta diciembre.
- **G2**: gasto de los tres meses siguientes al del recorte (hasta septiembre).

Se espera que sea **mayor que cero** en los dos. El resultado se recorta en el
percentil 99 de cada año, porque hay programas chicos con valores extremos.

## Regla de decisión

"Compatible con un efecto causal" solo si se cumple todo:

1. El IC 95% (errores agrupados por programa) excluye el cero, con el signo
   esperado.
2. Sorteando los recortes dentro del mismo mes y quintil, p < 0,025.
3. Control falso: con el gasto de los tres meses *anteriores* al recorte,
   ajustando por el ritmo previo a esos meses, el IC incluye el cero.
4. El signo no cambia al sacar de a un año ni de a una jurisdicción.

Si falla alguna, "no concluyente" y cuál. Si falla solo la 3, se dice que los
programas recortados ya venían gastando distinto.
