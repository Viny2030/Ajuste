// Idioma de la interfaz (ES/EN). El HTML se escribe en español y acá se traduce lo que
// se muestra: textos fijos (T) y textos armados con datos (R). Nombres de organismos,
// programas, proveedores y demás datos no están en el diccionario y quedan como vienen.
// Un texto nuevo en español queda sin traducir hasta agregarlo al diccionario.
(() => {
  const CFG = {"donde": "header,.header", "enlaces": ["/treemap", "/manual"]};
  const T = {
   "La fuente no publicó datos nuevos": "The source has not published new data",
   "Reporte diario de licitaciones y contratos": "Daily report of tenders and contracts",
   "Reporte diario de contrataciones": "Daily procurement report",
   "Adjudicaciones COMPR.AR 2016-2026": "COMPR.AR awards 2016-2026",
   "Boletín Oficial · COMPR.AR · TGN": "Official Gazette · COMPR.AR · TGN",
   "días hábiles": "business days",
   "cruce manual (la fuente publica por períodos)": "manual cross-check (the source publishes by period)",
   "Contratos de JGM, SGP y Presidencia": "Contracts of the Chief of Cabinet Office, General Secretariat and Presidency",
   "Nómina de autoridades": "List of officials",
   "Mapa del Estado (carga manual)": "State organisation map (manual load)",
   "manual, mensual": "manual, monthly",
   "Coincidencias entre nómina y proveedores": "Matches between officials and suppliers",
   "Cálculo propio (contratos y nómina)": "Own calculation (contracts and officials)",
   "Presupuesto de la JGM 2026": "Chief of Cabinet Office budget 2026",
   "Informes de auditoría interna de la SIGEN": "SIGEN internal audit reports",
   "SIGEN (Archivo Web)": "SIGEN (web archive)",
   "semanal (puede requerir carga manual)": "weekly (may require manual load)",
   "Índice de riesgo (IRI) por organismo": "Risk index (IRI) by agency",
   "Justicia · Legislativo · Senadores · COMPR.AR": "Judiciary · Chamber of Deputies · Senate · COMPR.AR",
   "Riesgo de contratación y grafo de proveedores": "Procurement risk and supplier graph",
   "Casos y resoluciones": "Cases and resolutions",
   "OCDE (2026) · resoluciones de cada autoridad": "OECD (2026) · resolutions from each authority",
   "carga manual": "manual load",
   "Presencia en Argentina (filiales y CUIT)": "Presence in Argentina (subsidiaries and CUIT)",
   "Relevamiento propio sobre fuentes públicas": "Own survey of public sources",
   "sin fecha de corte": "no cut-off date",
   "No tiene un plazo de actualización definido.": "It has no defined update deadline.",
   "Novedades del DOJ y la SFO": "DOJ and SFO news",
   "ninguna sin revisar": "none pending review",
   "Presupuesto y cifras verificadas": "Budget and verified figures",
   "Inflación usada para deflactar": "Inflation used for deflating",
   "INDEC vía BCRA": "INDEC via BCRA",
   "Índices macroeconómicos": "Macroeconomic indices",
   "Decisiones Administrativas": "Administrative Decisions",
   "Boletín Oficial": "Official Gazette",
   "Solo se publican cuando hay una nueva: no tienen plazo.": "They are only published when there is a new one: no deadline.",
   "Indicadores sociales": "Social indicators",
   "DEIS (Salud) · SNIC (Seguridad)": "DEIS (Health) · SNIC (Security)",
   "Anuario 2024 (DEIS) / Informe 2024 (SNIC)": "2024 Yearbook (DEIS) / 2024 Report (SNIC)",
   "quincenal": "fortnightly",
   "Declaraciones juradas": "Asset declarations",
   "Oficina Anticorrupción (datos.jus.gob.ar)": "Anti-Corruption Office (datos.jus.gob.ar)",
   "la fuente publica por ejercicio": "the source publishes by fiscal year",
   "Constancias de inscripción": "Tax registration records",
   "Magistrados, vacantes y renuncias": "Judges, vacancies and resignations",
   "Otros datasets de Justicia": "Other justice datasets",
   "Corte Suprema: composición, anuarios y presupuesto": "Supreme Court: composition, yearbooks and budget",
   "CSJN (carga manual)": "CSJN (manual load)",
   "manual, con aviso semanal de cambios": "manual, with a weekly change alert",
   "Nómina, bloques y distritos": "Members, caucuses and districts",
   "composición vigente": "current composition",
   "Asistencia por diputado (NAPE)": "Attendance by deputy (NAPE)",
   "HCDN — estadísticas de asistencia (PDF)": "HCDN — attendance statistics (PDF)",
   "diaria (la HCDN publica por período)": "daily (HCDN publishes by period)",
   "Proyectos presentados (PDA)": "Bills introduced (PDA)",
   "HCDN — portal de datos (CKAN)": "HCDN — data portal (CKAN)",
   "sin actualizar hoy (se conservan los valores anteriores)": "not updated today (previous values are kept)",
   "Presupuesto HCDN (crédito y devengado)": "HCDN budget (appropriation and accrued)",
   "Presupuesto Abierto — SAF 313": "Open Budget — SAF 313",
   "Presupuesto Abierto — SAF 312": "Open Budget — SAF 312",
   "Presupuesto Abierto": "Open Budget",
   "Presupuesto Abierto (MECON)": "Open Budget (MECON)",
   "diaria (la fuente publica cortes periódicos)": "daily (the source publishes periodic cut-offs)",
   "Autonomía presupuestaria (IAP)": "Budget autonomy (IAP)",
   "Indicadores anuales de referencia (CRC, RPS, COLS, RLS, IAD, TVD)": "Annual reference indicators (CRC, RPS, COLS, RLS, IAD, TVD)",
   "HCDN Transparencia · Directorio Legislativo · Reglamento HCDN": "HCDN Transparency · Directorio Legislativo · HCDN Rules of Procedure",
   "anual (carga manual)": "annual (manual load)",
   "Valores fijos en el HTML: se actualizan a mano cuando se publica el balance anual.": "Fixed values in the page: updated by hand when the annual report is published.",
   "Nómina, bloques y provincias": "Members, caucuses and provinces",
   "Reportes por partido y provincia": "Reports by party and province",
   "Comisiones": "Committees",
   "integración vigente": "current membership",
   "Versiones taquigráficas de las sesiones": "Session transcripts",
   "diaria (hay sesiones de marzo a noviembre)": "daily (sessions run from March to November)",
   "Dieta de los senadores (recibo oficial)": "Senators' allowance (official pay slip)",
   "senado.gob.ar (recibo oficial PDF)": "senado.gob.ar (official pay slip PDF)",
   "diaria (el Senado publica un recibo por mes)": "daily (the Senate publishes one slip per month)",
   "El monitor revisa el recibo todos los días; si el período no avanza, el Senado no publicó uno nuevo.": "The monitor checks the slip every day; if the period does not advance, the Senate has not published a new one.",
   "Presupuesto del Senado (crédito vigente)": "Senate budget (current appropriation)",
   "manual (valor escrito en las páginas)": "manual (value written in the pages)",
   "Valor fijo en el HTML: se actualiza a mano con el último corte de Presupuesto Abierto.": "Fixed value in the page: updated by hand with the latest Open Budget cut-off.",
   "semanal": "weekly",
   "mensual": "monthly",
   "Cargando…": "Loading…",
   "Cargando...": "Loading...",
   "Cargando datos...": "Loading data...",
   "Cargando datos…": "Loading data…",
   "Sin datos": "No data",
   "Sin datos.": "No data.",
   "Detalle": "Detail",
   "Estado": "Status",
   "Organismo": "Agency",
   "Organismos": "Agencies",
   "Proveedor": "Supplier",
   "Proveedores": "Suppliers",
   "Fuente": "Source",
   "Monto": "Amount",
   "Todos": "All",
   "Tipo": "Type",
   "Riesgo": "Risk",
   "Nombre": "Name",
   "Apellido": "Last name",
   "Archivo": "File",
   "Cómo funciona este sitio": "How this site works",
   "Relación con los otros sitios del ecosistema": "How this site connects to the rest of the ecosystem",
   "Argentina · Pesos (ARS)": "Argentina · Pesos (ARS)",
   "Caja de Ahorro": "Savings account",
   "Titular": "Holder",
   "Argentina · Dólares (USD)": "Argentina · US dollars (USD)",
   "Caja de Ahorro Dólares": "US dollar savings account",
   "Caja Ahorro Dólares": "US dollar savings account",
   "Caja de Ahorro en Dólares": "US dollar savings account",
   "Caja de Ahorro · Pesos": "Savings account · Pesos",
   "Caja de Ahorro · Dólares": "Savings account · US dollars",
   "Desde el Exterior (USD Wire)": "From abroad (USD wire)",
   "Banco": "Bank",
   "Beneficiario": "Beneficiary",
   "Dirección": "Address",
   "Cuenta USD": "USD account",
   "Número de cuenta": "Account number",
   "Número": "Number",
   "Investigador en economía política y fenómenos de corrupción. Doctor en Ciencias Económicas. Autor de la teoría de": "Researcher in political economy and corruption phenomena. PhD in Economics. Author of the theory of",
   "Investigador en economía política y fenómenos de corrupción. Autor de la teoría de": "Researcher in political economy and corruption phenomena. Author of the theory of",
   "Transferencia Regresiva de Ingresos": "Regressive Income Transfer",
   "y desarrollador del algoritmo aplicado al análisis de contrataciones públicas.": "and developer of the algorithm applied to the analysis of public procurement.",
   "Publicaciones en": "Published in",
   "(Emerald Publishing). Asesor en transparencia y auditoría algorítmica del gasto público.": "(Emerald Publishing). Adviser on transparency and algorithmic auditing of public spending.",
   "(Emerald Publishing) · Asesor en transparencia y auditoría algorítmica del gasto público.": "(Emerald Publishing) · Adviser on transparency and algorithmic auditing of public spending.",
   "📅 De dónde salen estos datos y cuándo se actualizaron": "📅 Where this data comes from and when it was updated",
   "todo al día": "all up to date",
   "Al día": "Up to date",
   "Atrasado": "Behind",
   "Dato": "Data",
   "Período que cubre": "Period covered",
   "Última carga": "Last load",
   "diaria": "daily",
   "manual": "manual",
   "Que el sitio se haya actualizado hoy no significa que el dato sea de hoy: la columna “Período que cubre” dice a qué fecha corresponde.": "A site updated today does not mean the data is from today: the “Period covered” column shows the date it refers to.",
   "📊 Dashboard": "📊 Dashboard",
   "📖 Manual": "📖 Manual",
   "📘 Manual": "📘 Manual",
   "ⓘ": "ⓘ",
   "billones de $ de 2023": "trillion $ (2023)",
   "nominal (pesos corrientes)": "nominal (current pesos)",
   "ganancia real (pp)": "real gain (pp)",
   "recorte nominal %": "nominal cut %",
   "Monitor de Ajuste Presupuestario ·": "Budget Cuts Monitor ·",
   "BM en USD": "Monetary base in USD",
   "Monitor de Ajuste Presupuestario": "Budget Cuts Monitor",
   "Presupuesto 2023 → 2026 · ① Nominal · ② Real (IPC) · ③ USD constantes": "Budget 2023 → 2026 · ① Nominal · ② Real (CPI) · ③ Constant USD",
   "programas en el ranking": "programmes in the ranking",
   "los 500 con mayor caída real": "the 500 with the largest real fall",
   "variación real del gasto total": "real change in total spending",
   "vigente 2026 a la fecha vs vigente 2023, a precios de 2023 ⓘ": "current 2026 budget to date vs 2023, at 2023 prices ⓘ",
   "vigente 2026 a la fecha vs vigente 2023, a precios de 2023": "current 2026 budget to date vs 2023, at 2023 prices",
   "deflactor 2026 / 2023": "2026 / 2023 deflator",
   "precios promedio de cada año": "average prices of each year",
   "programas con ajuste >50%": "programmes cut by >50%",
   "pérdida real de más de la mitad": "real loss of more than half",
   "ranking": "ranking",
   "por inciso": "by expenditure item",
   "nominal vs real": "nominal vs real",
   "📈 evolución real": "📈 real trend",
   "detalle de partidas": "budget lines",
   "💵 base monetaria": "💵 monetary base",
   "📊 resumen": "📊 summary",
   "⚖️ licuación vs recorte": "⚖️ inflation erosion vs cuts",
   "🏥 salud": "🏥 health",
   "👴 jubilaciones": "👴 pensions",
   "📚 capital humano": "📚 human capital",
   "🏗️ obra pública": "🏗️ public works",
   "💼 salario público": "💼 public payroll",
   "🏥 impacto social": "🏥 social impact",
   "🧱 mapa del presupuesto": "🧱 budget map",
   "programas con mayor ajuste real": "programmes with the largest real cuts",
   "① Ajuste nominal": "① Nominal change",
   "— variación en pesos corrientes vs 2023 |": "— change in current pesos vs 2023 |",
   "② Ajuste real": "② Real change",
   "— deflactado por IPC |": "— deflated by CPI |",
   "③ Ajuste USD": "③ Change in USD",
   "— variación en dólares constantes": "— change in constant US dollars",
   "todas las jurisdicciones": "all jurisdictions",
   "Todas las jurisdicciones": "All jurisdictions",
   "top 10": "top 10",
   "incluir posibles reclasificaciones ⚠": "include possible reclassifications ⚠",
   "① nominal": "① nominal",
   "② real negativo": "② real, negative",
   "② real positivo": "② real, positive",
   "variación real por tipo de gasto": "real change by type of spending",
   "licuación inflacionaria por inciso": "inflation erosion by item",
   "tabla por inciso": "table by item",
   "inciso": "item",
   "vigente 2023": "budget 2023",
   "vigente 2026": "budget 2026",
   "2026 a precios 2023": "2026 at 2023 prices",
   "var. real": "real chg.",
   "1 — Gastos en personal": "1 — Staff costs",
   "2 — Bienes de consumo": "2 — Consumables",
   "3 — Servicios no personales": "3 — Non-personal services",
   "4 — Bienes de uso": "4 — Capital goods",
   "5 — Transferencias": "5 — Transfers",
   "6 — Incremento de activos financieros": "6 — Increase in financial assets",
   "7 — Servicio de la deuda y disminución de otros pasivos": "7 — Debt service and reduction of other liabilities",
   "8 — Otros gastos": "8 — Other spending",
   "① ajuste nominal vs ② ajuste real": "① nominal change vs ② real change",
   "evolución del gasto público real — pesos constantes enero 2023": "real public spending over time — constant January 2023 pesos",
   "variación real interanual": "year-on-year real change",
   "detalle completo de partidas": "full list of budget lines",
   "todos": "all",
   "solo reducciones": "cuts only",
   "solo incrementos": "increases only",
   "programa": "programme",
   "nominal %": "nominal %",
   "real % ②": "real % ②",
   "licuación": "erosion",
   "estado": "status",
   "⚠ revisar": "⚠ check",
   "Base Monetaria": "Monetary base",
   "billones de pesos": "trillion pesos",
   "hoy": "today",
   "Variación acumulada": "Cumulative change",
   "desde dic 2023": "since Dec 2023",
   "Multiplicador": "Multiplier",
   "veces respecto al inicio": "times the starting value",
   "millones de dólares": "million US dollars",
   "Cargando datos del BCRA...": "Loading Central Bank data...",
   "Evolución mensual — Base Monetaria (billones de $)": "Monthly trend — Monetary base (trillion $)",
   "Período": "Period",
   "Base Monetaria (B$)": "Monetary base (T$)",
   "Var. vs dic-2023": "Chg. vs Dec 2023",
   "variación nominal total": "total nominal change",
   "variación real total": "total real change",
   "licuación (pp)": "erosion (pp)",
   "jurisdicciones comparables": "comparable jurisdictions",
   "composición del ajuste por jurisdicción": "make-up of the change by jurisdiction",
   "Variación real = recorte nominal (baja en pesos) + licuación (crédito que no acompañó la inflación). Todas las partidas, ponderado por monto.": "Real change = nominal cut (fall in pesos) + erosion (budget that did not keep up with inflation). All budget lines, weighted by amount.",
   "por licuación": "by erosion",
   "por recorte real": "by real cut",
   "por ajuste total": "by total change",
   "top 15": "top 15",
   "top 25": "top 25",
   "todas": "all",
   "recorte real": "real cut",
   "ganancia real": "real gain",
   "mapa: licuación vs recorte": "map: erosion vs cuts",
   "proporción licuación / recorte": "erosion / cut ratio",
   "tabla — jurisdicciones": "table — jurisdictions",
   "jurisdicción": "jurisdiction",
   "real %": "real %",
   "recorte nominal (pp)": "nominal cut (pp)",
   "tipo": "type",
   "⏳ Cargando…": "⏳ Loading…",
   "variación 2023 → 2026 a la fecha": "change 2023 → 2026 to date",
   "crédito vigente: nominal vs a precios de 2023": "current budget: nominal vs 2023 prices",
   "detalle": "detail",
   "licuación %": "erosion %",
   "Jubilaciones y Previsión Social": "Pensions and social security",
   "jur 75 Trabajo (2023) → jur 88 Capital Humano (2026) · programas previsionales 16, 17, 21, 30 y 31": "jur. 75 Labour (2023) → jur. 88 Human Capital (2026) · pension programmes 16, 17, 21, 30 and 31",
   "Capital Humano (educación, niñez y empleo)": "Human Capital (education, childhood and employment)",
   "jur 70 Educación + 75 Trabajo + 85 Desarrollo Social (2023) → jur 88 Capital Humano (2026), sin jubilaciones · No se puede separar niñez de educación: en 2026 están en la misma jurisdicción": "jur. 70 Education + 75 Labour + 85 Social Development (2023) → jur. 88 Human Capital (2026), excluding pensions · Childhood cannot be separated from education: in 2026 they are in the same jurisdiction",
   "Obra Pública e Infraestructura": "Public works and infrastructure",
   "jur 64 Obras Públicas + 57 Transporte + 65 Desarrollo Territorial (2023) → jur 50 Economía, programas de infraestructura (2026)": "jur. 64 Public Works + 57 Transport + 65 Territorial Development (2023) → jur. 50 Economy, infrastructure programmes (2026)",
   "Salario Público — Inciso 1 (Personal)": "Public payroll — Item 1 (Staff)",
   "Todos los ministerios · inciso_id = 1 · Deflactado por IPC": "All ministries · inciso_id = 1 · CPI-deflated",
   "variación real por jurisdicción": "real change by jurisdiction",
   "licuación salarial": "salary erosion",
   "programa / jurisdicción": "programme / jurisdiction",
   "⏳ Cargando resumen sectorial…": "⏳ Loading sector summary…",
   "comparativa sectorial 2023 → 2026 — 5 KPIs por sector (desde /api/v1/analisis/sector)": "sector comparison 2023 → 2026 — 5 KPIs per sector (from /api/v1/analisis/sector)",
   "variación real por sector — comparativo": "real change by sector — comparison",
   "gasto total de la APN a precios de 2023 — crédito vigente de cada año": "total national administration spending at 2023 prices — current budget of each year",
   "Datos reales por año (Presupuesto Abierto). No hay serie anual por sector: las reorganizaciones ministeriales impiden un mapeo año a año.": "Actual data by year (Presupuesto Abierto). There is no yearly series by sector: ministerial reorganisations prevent year-by-year mapping.",
   "Educación": "Education",
   "Ver pestaña \"capital humano\"": "See the \"human capital\" tab",
   "Cargando indicadores…": "Loading indicators…",
   "📊 Indicadores de Impacto Social Real": "📊 Real social impact indicators",
   "Indicadores de resultado social con fuente oficial verificada (DEIS, INDEC, SNIC): último dato anterior al cambio de gestión y último dato disponible. Muestran la evolución, no una relación causal con el presupuesto. Fuentes enlazadas en cada tarjeta.": "Social outcome indicators from verified official sources (DEIS, INDEC, SNIC): last figure before the change of government and latest available. They show the trend, not a causal link with the budget. Sources are linked on each card.",
   "Cargando indicadores sociales…": "Loading social indicators…",
   "Nota:": "Note:",
   "Esta herramienta es de carácter": "This tool is",
   "experimental y académico": "experimental and academic",
   ". Los datos provienen de fuentes públicas oficiales. Los resultados son": ". The data come from official public sources. The results are",
   "indicadores algorítmicos": "algorithmic indicators",
   "— no implican juicio de valor ni acusación.": "— they imply no value judgement or accusation.",
   "🧡 Apoyar este proyecto — Donaciones voluntarias": "🧡 Support this project — voluntary donations",
   "Si este proyecto te resulta útil, podés apoyarlo con una donación voluntaria.": "If you find this project useful, you can support it with a voluntary donation.",
   "2026 a la fecha: el crédito vigente todavía puede cambiar hasta el cierre (suelen sumarse DA y DNU en el último trimestre, lo que achica el recorte) y los precios promedio usan 11 meses publicados (con el año completo el recorte crece). Los dos efectos van en sentidos opuestos.": "2026 to date: the current budget can still change before year end (administrative decisions and emergency decrees are usually added in the last quarter, which shrinks the cut) and average prices use 11 published months (with the full year the cut grows). The two effects work in opposite directions.",
   "Control con Series de Tiempo (datos.gob.ar): 46 meses, 2023-01 a 2026-10; sin diferencias.": "Checked against Series de Tiempo (datos.gob.ar): 46 months, 2023-01 to 2026-10; no differences.",
   "caída nominal de más del 90 %: puede ser eliminación real o traslado del gasto a otro programa o inciso": "nominal fall of more than 90%: it may be a real elimination or a move of the spending to another programme or item",
   "⚠ caída nominal de más del 90 %: puede ser eliminación real o traslado del gasto a otro programa o inciso": "⚠ nominal fall of more than 90%: it may be a real elimination or a move of the spending to another programme or item",
   "Caídas nominales de más del 90 %: suelen ser programas cerrados o trasladados a otro código, no un recorte de ese tamaño": "Nominal falls of more than 90% are usually programmes closed or moved to another code, not a cut of that size",
   "buscar programa...": "search programme...",
   "2023 — gasto real": "2023 — real spending",
   "2024 — gasto real": "2024 — real spending",
   "2025 — gasto real": "2025 — real spending",
   "2026 — gasto real": "2026 — real spending",
   "base": "base",
   "Ejercicio": "Fiscal year",
   "Real (precios 2023)": "Real (2023 prices)",
   "Factor IPC": "CPI factor",
   "Var. real YoY": "Real chg. YoY",
   "nominal": "nominal",
   "real IPC": "real CPI",
   "real IPC %": "real CPI %",
   "Obra Publica / Infraestructura": "Public works / Infrastructure",
   "🏗️ Obra Publica / Infraestructura": "🏗️ Public works / Infrastructure",
   "Jubilaciones y Pensiones": "Retirement and pensions",
   "👴 Jubilaciones y Pensiones": "👴 Retirement and pensions",
   "Jubilaciones Fuerzas Armadas y Seguridad": "Armed and security forces pensions",
   "Capital Humano (Educ + Ninez + Empleo)": "Human Capital (Educ. + Childhood + Employment)",
   "📚 Capital Humano": "📚 Human Capital",
   "Salud": "Health",
   "🏥 Salud": "🏥 Health",
   "Seguridad (Fuerzas Federales)": "Security (federal forces)",
   "Defensa Nacional": "National defence",
   "⚔️ Defensa Nacional": "⚔️ National defence",
   "🚔 Seguridad": "🚔 Security",
   "Sector": "Sector",
   "Jurisdicciones": "Jurisdictions",
   "Vigente 2023 (M)": "Budget 2023 (M)",
   "Vigente 2026 (M)": "Budget 2026 (M)",
   "Var. Nominal": "Nominal chg.",
   "Var. Real IPC": "Real chg. (CPI)",
   "Var. Real USD": "Real chg. (USD)",
   "Fuente: Presupuesto Abierto · Mapeo por jurisdicción · Deflactado IPC INDEC": "Source: Presupuesto Abierto · Mapped by jurisdiction · Deflated with INDEC CPI",
   "No se incluyen 13 jurisdicciones reorganizadas entre años (ver pestañas sectoriales).": "13 jurisdictions reorganised between years are not included (see the sector tabs).",
   "recorte en pesos": "cut in pesos",
   "licuado": "eroded",
   "incremento real": "real increase",
   "Crédito vigente 2023": "Current budget 2023",
   "Crédito Vigente 2026": "Current budget 2026",
   "pesos corrientes": "current pesos",
   "poder de compra real": "real purchasing power",
   "Detalle por programa: endpoint": "Detail by programme: endpoint",
   "programas": "programmes",
   "inciso 1 personal": "item 1 staff",
   "var. real pond.": "weighted real chg.",
   "deflactado IPC": "CPI-deflated",
   "con reducción real": "with a real reduction",
   "licuación pond.": "weighted erosion",
   "↓ cae en términos reales": "↓ falls in real terms",
   "↑ sube en términos reales": "↑ rises in real terms",
   "variación real 2026 vs 2023 · Prestaciones previsionales ANSES 2023 → 2026": "real change 2026 vs 2023 · ANSES pension benefits 2023 → 2026",
   "Vigente 2023 ($ mil M)": "Budget 2023 ($ billion)",
   "Vigente 2026 ($ mil M)": "Budget 2026 ($ billion)",
   "ℹ Movilidad jubilatoria por decreto desde 2024": "ℹ Pension indexation by decree since 2024",
   "ℹ Fusión en jur 88 Capital Humano 2026": "ℹ Merged into jur. 88 Human Capital 2026",
   "Presupuesto Abierto · Ministerio de Economía": "Presupuesto Abierto · Ministry of Economy",
   "Sueldos Estatales (Masa Salarial)": "State salaries (wage bill)",
   "variación real 2026 vs 2023 · Inciso 1 Personal — todas las jurisdicciones 2023 → 2026": "real change 2026 vs 2023 · Item 1 Staff — all jurisdictions 2023 → 2026",
   "ℹ Incluye personal civil y fuerzas de seguridad": "ℹ Includes civil staff and security forces",
   "ℹ No incluye empresas públicas": "ℹ Excludes state-owned companies",
   "Presupuesto Abierto · Inciso 1 Personal": "Presupuesto Abierto · Item 1 Staff",
   "Obra Pública / Inversión Real": "Public works / Real investment",
   "variación real 2026 vs 2023 · Infraestructura y obras de capital 2023 → 2026": "real change 2026 vs 2023 · Infrastructure and capital works 2023 → 2026",
   "ℹ Reorganización ministerial 2024: jur 64/57/65 → jur 50": "ℹ 2024 ministerial reorganisation: jur. 64/57/65 → jur. 50",
   "ℹ Recorte histórico en inversión pública": "ℹ Record cut in public investment",
   "Presupuesto Abierto · Ministerio de Infraestructura": "Presupuesto Abierto · Ministry of Infrastructure",
   "variación real 2026 vs 2023 · Presupuesto total Salud 2023 → 2026": "real change 2026 vs 2023 · Total health budget 2023 → 2026",
   "ℹ Se excluyen transferencias especiales prg 23/36/69/70": "ℹ Special transfers prg 23/36/69/70 excluded",
   "Presupuesto Abierto · Ministerio de Salud jur 80": "Presupuesto Abierto · Ministry of Health jur. 80",
   "👶 Mortalidad infantil": "👶 Infant mortality",
   "↑ sube": "↑ up",
   "↓ baja": "↓ down",
   "‰ nacidos vivos · Muertes de menores de 1 año": "‰ live births · Deaths under 1 year of age",
   "ℹ Las muertes bajaron (3.689 → 3.513) porque cayeron los nacimientos (460.902 → 413.135); la tasa subió.": "ℹ Deaths fell (3,689 → 3,513) because births fell (460,902 → 413,135); the rate rose.",
   "ℹ Primera suba de la tasa en más de 20 años.": "ℹ First rise in the rate in more than 20 years.",
   "DEIS · Ministerio de Salud · Estadísticas Vitales 2024": "DEIS · Ministry of Health · Vital Statistics 2024",
   "🏥 Mortalidad neonatal": "🏥 Neonatal mortality",
   "‰ nacidos vivos · Muertes de menores de 28 días": "‰ live births · Deaths under 28 days of age",
   "ℹ Componente neonatal de la mortalidad infantil.": "ℹ Neonatal component of infant mortality.",
   "📉 Pobreza": "📉 Poverty",
   "% personas · Personas bajo la línea de pobreza (31 aglomerados)": "% of people · People below the poverty line (31 urban areas)",
   "Base 2.º sem 2023": "Base: 2nd half 2023",
   "Último (1.º sem 2025)": "Latest (1st half 2025)",
   "2.º sem 2023:": "2nd half 2023:",
   "· 1.º sem 2024:": "· 1st half 2024:",
   "· 2.º sem 2024:": "· 2nd half 2024:",
   "· 1.º sem 2025:": "· 1st half 2025:",
   "ℹ Pico de 52,9 % en el 1.º semestre de 2024.": "ℹ Peak of 52.9% in the 1st half of 2024.",
   "INDEC · Encuesta Permanente de Hogares": "INDEC · Permanent Household Survey",
   "🍽️ Indigencia": "🍽️ Extreme poverty",
   "% personas · Personas bajo la línea de indigencia (31 aglomerados)": "% of people · People below the extreme poverty line (31 urban areas)",
   "ℹ Pico de 18,1 % en el 1.º semestre de 2024.": "ℹ Peak of 18.1% in the 1st half of 2024.",
   "🧠 Suicidios": "🧠 Suicides",
   "casos · Muertes por suicidio registradas": "cases · Recorded deaths by suicide",
   "ℹ Tasa cercana a 9 por 100.000 habitantes en ambos años.": "ℹ Rate close to 9 per 100,000 inhabitants in both years.",
   "ℹ Dato preliminar 2025 informado en prensa: 5.209 casos (a confirmar con el informe oficial).": "ℹ Preliminary 2025 figure reported in the press: 5,209 cases (to be confirmed by the official report).",
   "SNIC · Ministerio de Seguridad": "SNIC · Ministry of Security",
   "Sin datos 2026 para graficar.": "No 2026 data to plot.",
   "leve caída": "slight fall",
   "No se pudo conectar con /api/social/kpis": "Could not connect to /api/social/kpis",
   "⚠️ No se pudo conectar con la API": "⚠️ Could not connect to the API",
   "Asegurate de que uvicorn esté corriendo.": "Make sure uvicorn is running.",
   "2026 a la fecha: el crédito puede cambiar hasta el cierre": "2026 to date: the budget can change before year end"
  };
  const R = [
    [/^hasta (\d{4}-\d{2}-\d{2})$/, "through $1"],
    [/^hasta (\d{4}-\d{2})$/, "through $1"],
    [/^publicado hasta (\d{4}-\d{2}-\d{2})$/, "published through $1"],
    [/^descargada el (\d{4}-\d{2}-\d{2})$/, "downloaded on $1"],
    [/^al (\d{4}-\d{2}-\d{2})$/, "as of $1"],
    [/^generado el (\d{4}-\d{2}-\d{2})$/, "generated on $1"],
    [/^consultadas hasta (\d{4}-\d{2}-\d{2})$/, "queried through $1"],
    [/^revisado el (\d{4}-\d{2}-\d{2})$/, "reviewed on $1"],
    [/^última publicada el (\d{4}-\d{2}-\d{2})$/, "latest published on $1"],
    [/^última sesión publicada: (\d{4}-\d{2}-\d{2})$/, "latest session published: $1"],
    [/^(\d+) coincidencias$/, "$1 matches"],
    [/^(\d+) reportes guardados\.$/, "$1 reports saved."],
    [/^(\d+) vectores$/, "$1 vectors"],
    [/^ejercicios? (\d{4}(?:-\d{4})?)$/, "fiscal year $1"],
    [/^ejercicio (\d{4}), consolidado al (.+)$/, "fiscal year $1, consolidated as of $2"],
    [/^ejercicio (\d{4}) cerrado$/, "fiscal year $1, closed"],
    [/^ejercicio (\d{4}) al (\d+) Diciembre (\d{4})$/, "fiscal year $1 as of $2 December $3"],
    [/^expedientes (\d{4}-\d{4})$/, "bills $1"],
    [/^año (\d{4})$/, "year $1"],
    [/^Período (\d+) (\S+) al (\S+)$/, "Session $1, $2 to $3"],
    [/^recibo de Enero (\d{4})$/, "January $1 pay slip"],
    [/^crédito vigente (\d{4}) al (\S+)$/, "current appropriation $1 as of $2"],
    [/^dic-(\d{4}) a mar-(\d{4})$/, "Dec $1 to Mar $2"],
    [/^archivo local (.+)$/, "local file $1"],
    [/^Cargadas (\d+) de las (\d+) resoluciones del informe\.$/, "$1 of the $2 resolutions in the report are loaded."],
    [/^jur (\d+) · Deflactado por IPC · Endpoint (\S+)$/, 'jur. $1 · CPI-deflated · Endpoint $2'],
    [/^precios promedio · IPC hasta (\S+) · ✓ coincide con INDEC$/, 'average prices · CPI up to $1 · ✓ matches INDEC'],
    [/^pérdida real de más de la mitad · (\d+) a revisar ⚠$/, 'real loss of more than half · $1 to check ⚠'],
    [/^(\d+) ocultos; siguen en «detalle de partidas»$/, '$1 hidden; still listed under “budget lines”'],
    [/^(.*)% vs año anterior$/, '$1% vs previous year'],
    [/^Deflactor 2026\/2023 \(precios promedio\): (\S+) · TC promedio 2023: (\S+) · 2026: (\S+) · Base: crédito vigente$/, '2026/2023 deflator (average prices): $1 · Average exchange rate 2023: $2 · 2026: $3 · Basis: current budget'],
    [/^Var\. Real IPC ×(.*)$/, 'Real chg. CPI ×$1'],
    [/^Fuente: Presupuesto Abierto · Mapeo por jurisdicción · IPC ×(.*)$/, 'Source: Presupuesto Abierto · Mapped by jurisdiction · CPI ×$1'],
    [/^Gasto por sector, crédito vigente · deflactor ×(\S+) \(IPC hasta (\S+)\)$/, 'Spending by sector, current budget · deflator ×$1 (CPI up to $2)'],
    [/^Último \((.*)\)$/, 'Latest ($1)'],
    [/^8 – Otros gastos,fuera de escala: (.*)$/, '8 – Other spending, off the scale: $1'],
    [/^1 – Gastos en personal$/, '1 – Staff costs'], [/^2 – Bienes de consumo$/, '2 – Consumables'],
    [/^3 – Servicios no persona.*$/, '3 – Non-personal services'], [/^4 – Bienes de uso$/, '4 – Capital goods'],
    [/^5 – Transferencias$/, '5 – Transfers'], [/^6 – Incremento de activo.*$/, '6 – Financial assets'],
    [/^7 – Servicio de la deuda.*$/, '7 – Debt service'], [/^8 – Otros gastos$/, '8 – Other spending'],
  ];

  const originales = new WeakMap();   // nodo o elemento → texto en español
  let lang = 'es';

  function traducir(txt) {
    if (txt[0] === '[') {             // etiquetas de un gráfico, guardadas como lista
      try { return JSON.stringify(JSON.parse(txt).map(x => typeof x === 'string' ? traducir(x) : x)); } catch (e) {}
    }
    const limpio = txt.replace(/\s+/g, ' ').trim();
    if (!limpio) return txt;
    let en = Object.prototype.hasOwnProperty.call(T, limpio) ? T[limpio] : undefined;
    if (en === undefined) {
      for (const [re, por] of R) if (re.test(limpio)) { en = limpio.replace(re, por); break; }
    }
    if (en === undefined) return txt;
    return txt.match(/^\s*/)[0] + en + txt.match(/\s*$/)[0];
  }

  // Números escritos a la argentina → formato inglés (28.975 → 28,975 · 12,5% → 12.5%).
  // Lo que ya está en formato inglés (1,234) no se toca.
  const numeros = t => t
    .replace(/(?<![\d.,])[1-9]\d{0,2}(?:\.\d{3})+(?:,\d+)?(?!\d|[.,]\d)/g, n => n.replace(/[.,]/g, c => c === '.' ? ',' : '.'))
    .replace(/(?<![\d.,])(\d+),(\d{1,2}|\d{4,})(?!\d|,\d)/g, '$1.$2');
  const aIngles = txt => {
    const en = traducir(txt);
    if (txt[0] === '[') {
      try { return JSON.stringify(JSON.parse(en).map(x => typeof x === 'string' ? numeros(x) : x)); } catch (e) {}
    }
    return numeros(en);
  };

  const fuera = el => !el || el.closest('script,style,[data-no-i18n]' + (CFG.excluir ? ',' + CFG.excluir : ''));

  function campo(obj, clave, leer, escribir) {
    const guardados = originales.get(obj) || {};
    const actual = leer();
    // Si la página reescribió el texto, ese es el nuevo original
    if (!guardados[clave] || (actual !== guardados[clave].es && actual !== guardados[clave].en))
      guardados[clave] = { es: actual, en: aIngles(actual) };
    originales.set(obj, guardados);
    const nuevo = guardados[clave][lang];
    if (nuevo !== actual) escribir(nuevo);
  }

  function nodo(n) {
    if (n.nodeType === 3) {
      if (!fuera(n.parentElement)) campo(n, 'txt', () => n.nodeValue, v => { n.nodeValue = v; });
      return;
    }
    if (n.nodeType !== 1 || fuera(n)) return;
    for (const a of ['title', 'placeholder'])
      if (n.hasAttribute(a)) campo(n, a, () => n.getAttribute(a), v => n.setAttribute(a, v));
    n.childNodes.forEach(nodo);
  }

  // Texto dibujado en canvas (ejes, globos y rótulos de los gráficos): no pasa por el DOM
  const pincel = window.CanvasRenderingContext2D && window.CanvasRenderingContext2D.prototype;
  if (pincel) {
    const pintar = pincel.fillText;
    const hechos = new Map();
    pincel.fillText = function (t, ...resto) {
      if (lang === 'en' && typeof t === 'string' && !fuera(this.canvas)) {
        if (!hechos.has(t)) hechos.set(t, aIngles(t).replace(/\bbillones\b|\bbill\.(?!\w)/g, 'trillion').replace(/fuera de escala/g, 'off scale').replace(/ajuste (nominal|real) %/g, '$1 change %'));
        t = hechos.get(t);
      }
      return pintar.call(this, t, ...resto);
    };
  }

  // Los gráficos en canvas: se traducen las etiquetas antes de cada dibujo
  if (window.Chart) Chart.register({
    id: 'i18n',
    beforeUpdate(chart) {
      const d = chart.data;
      if (d.labels) campo(d, 'labels', () => JSON.stringify(d.labels), v => { d.labels = JSON.parse(v); });
      d.datasets.forEach(s => { if (s.label) campo(s, 'label', () => s.label, v => { s.label = v; }); });
    },
  });

  // Botones ES / EN: si la página no los trae, se agregan al encabezado
  function botones() {
    if (document.querySelector('.lang-btn')) return;
    const estilo = document.createElement('style');
    estilo.textContent = '.lang-switch{display:inline-flex;gap:4px;margin-left:10px;vertical-align:middle}' +
      '.lang-switch.flota{position:fixed;top:10px;right:12px;z-index:9999}' +
      '.lang-btn{background:#fff;border:1px solid #64748b;color:#334155;border-radius:6px;padding:3px 9px;font-size:11px;font-weight:600;cursor:pointer}' +
      '.lang-btn[aria-pressed=true]{background:#334155;color:#fff}';
    document.head.appendChild(estilo);
    const caja = document.createElement('div');
    caja.className = 'lang-switch';
    caja.setAttribute('data-no-i18n', '');
    caja.setAttribute('role', 'group');
    caja.setAttribute('aria-label', 'Idioma / Language');
    caja.innerHTML = '<button type="button" class="lang-btn" data-lang="es">ES</button><button type="button" class="lang-btn" data-lang="en">EN</button>';
    const donde = CFG.donde && document.querySelector(CFG.donde);
    if (!donde) caja.classList.add('flota');
    (donde || document.body).appendChild(caja);
  }

  // Los enlaces a páginas que ya son bilingües llevan el idioma elegido
  function enlaces() {
    (CFG.enlaces || []).forEach(ruta => document.querySelectorAll('a[href^="' + ruta + '"]').forEach(a => {
      const u = new URL(a.getAttribute('href'), location.href);
      if (u.pathname !== ruta) return;
      if (lang === 'en') u.searchParams.set('lang', 'en'); else u.searchParams.delete('lang');
      a.setAttribute('href', u.pathname + u.search + u.hash);
    }));
  }

  const titulo = document.title;
  function poner(nuevo) {
    lang = nuevo;
    document.documentElement.lang = nuevo;
    try { localStorage.setItem('lang', nuevo); } catch (e) {}
    nodo(document.body);
    document.title = nuevo === 'en' ? traducir(titulo) : titulo;
    document.querySelectorAll('.lang-btn').forEach(b => b.setAttribute('aria-pressed', b.dataset.lang === nuevo));
    enlaces();
    if (window.Chart) Object.values(Chart.instances).forEach(c => c.update());
    if (CFG.manual && typeof window[CFG.manual] === 'function') window[CFG.manual](nuevo);
  }

  function iniciar() {
    botones();
    new MutationObserver(cambios => {
      if (lang === 'es') return;
      for (const c of cambios) {
        if (c.type === 'childList') c.addedNodes.forEach(nodo);
        else nodo(c.target);
      }
    }).observe(document.body, { subtree: true, childList: true, characterData: true,
                                attributes: true, attributeFilter: ['title', 'placeholder'] });
    document.querySelectorAll('.lang-btn').forEach(b => b.addEventListener('click', () => poner(b.dataset.lang)));
    let inicial = new URLSearchParams(location.search).get('lang');
    if (!inicial) { try { inicial = localStorage.getItem('lang'); } catch (e) {} }
    poner(inicial === 'en' ? 'en' : 'es');
    window.ponerIdioma = poner;
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar);
  else iniciar();
})();
