# Análisis de empresa y ofertas de empleo: rebAI (`rebai.ai`)

- **Fecha de inspección:** 2026-11-30
- **URL inspeccionada:** https://www.rebai.ai/#talento
- **Fuentes contrastadas:** [master_cv.md](../perfil/master_cv.md), [preferencias.json](../perfil/preferencias.json) y [tracker.json](./tracker.json) (donde actualmente no figura ninguna oferta de rebAI).

---

## 1. Radiografía de la empresa: ¿Qué es realmente rebAI?

* **Entidad legal y sede (verificado):** *Revenue by Artificial Intelligence Consulting, S.L.* (`CIF B70741244`), domiciliada en C/ María Tubau 3, Planta 1 (28050 Madrid) y con oficina operativa cerca de **Méndez Álvaro (Madrid)**.
* **Etapa y tamaño (verificado en sus JDs y `#team`):** Arrancó en **enero de 2025** con 3 personas. Lista **17 empleados con nombre y LinkedIn** en su web (más su Director de Operaciones, Damián Osorio) y declara como meta cerrar **2026 con ~40 personas**. Liderada por **Unai Obieta** (CEO, activo en DAMA España e IE) y **Pedro Antonio Santos Cano** (CTO). Cuenta con **2 recruiters internas** dedicadas (*María Conde* y *Ana Hernández*).
* **Modelo de negocio real (híbrido consultoría + producto propio):**
  1. **Consultoría / asignación a cliente enterprise (*outsourcing* especializado):** Es el motor de caja actual y el origen de casi todas sus vacantes abiertas (clientes citados en su web: *Leroy Merlin, Codere, Ferrovial, Celonis, Solarig, IskayPet, Merz Aesthetics, Porsche, SICPA, Lexer, Grupo ST*).
  2. **Aceleradores y plataformas agénticas propias (`reb*`):**
     * **`rebDev`:** Plataforma de desarrollo agéntico (requisitos, código, tests, docs y revisión con puertas de aprobación humana).
     * **`rebGov`:** Gobierno de agentes de IA (catálogo frente a *shadow AI*, permisos, evaluación previa a publicación, control de costes; mostrado en webinar el 22/09/2026).
     * **`rebForms`:** Fábrica de modernización de código *legacy* (Oracle Forms, PL/SQL, T-SQL, .NET, Java/Spring, COBOL) hacia web con IA y **comparador determinista** (+11.000 pruebas; demo técnica presentada por su CTO el 28/10/2026 en su evento *Al Grano* junto a CIOs/CTOs de Carrefour, Engie o Lexer).
* **Test Anti-*AI-Washing*:** **Superado (AI-Forward real, sin humo).** Aunque su negocio base es consultoría y no entrenan modelos fundacionales propios, publican criterios serios de ingeniería en producción (validación determinista en vez de fiarse de un LLM como juez, control de deriva en repositorios activos) y en su vacante de arquitectura citan explícitamente **`Claude Code, MCP, LangGraph, Langfuse, Promptfoo`**.
* **Salud financiera e incógnitas:** Sin rondas de VC anunciadas (*inferencia:* crecimiento *bootstrapped* financiado por facturación de clientes grandes). En ninguna oferta publican banda salarial (*fiabilidad salarial baja/desconocida* hasta entrevista con RRHH). No usan ATS externo (Greenhouse/Workday), sino **formulario propio en Next.js** directo a su equipo de selección.

---

## 2. Análisis de las 6 ofertas activas en `rebai.ai/#talento` frente al perfil

Las 6 URLs devuelven `HTTP 200` con formulario de inscripción activo, pero **ninguna de las 6 vacantes publicadas es un objetivo directo óptimo** por combinación de **seniority**, **idioma oral diario** o **presencialidad en Madrid**:

| Oferta activa (verificada 30/11/2026) | Exp. pedida | Modalidad / Ubicación | Stack principal | Match | Veredicto y motivo principal |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **[Digital Analyst (Retail)](https://www.rebai.ai/talento/digital-analyst-retail/)** | **≥ 2 años** (en Web Analytics) | Madrid · Híbrido (**3 días/sem** en oficina) | `GA4`, `SQL`, `BigQuery`, `Looker Studio`, `GCP` | **58%** | **No prioritaria.** Encaje fuerte en `SQL + BigQuery + GCP + Looker`, pero el rol es de *Marketing / Web Analytics* centrado en **GA4**, pide **inglés medio-alto** y exige **3 días/semana en Madrid** (muy pesado desde Valladolid). |
| **[ML / AI Engineer (MLOps) – Farma](https://www.rebai.ai/talento/ml-ai-engineer-mlops/)** | **3–5 años** | Madrid · **Oficina** *(contradicción con "híbrido" genérico abajo)* | `Python`, `LLMs/RAG`, `Agentes`, `Docker`, `CI/CD`, `APIs REST`, `SQL` | **60%** | **Descartar vacante.** El trabajo diario (llevar agentes/RAG/APIs en Python a producción) conecta de lleno con HORSE, pero es para un **hub EMEA** que exige **3–5 años**, **inglés profesional europeo** y presencialidad de oficina en Madrid. |
| **[Esp. Gobierno del Dato (Junior) – Retail](https://www.rebai.ai/talento/data-governance-junior-retail/)** | **0–2 años** | Madrid · Híbrido (**1 día/sem**, miércoles) | `Data Governance`, `Collibra`, `Power BI`, `GDPR`, nociones `dbt`/`GCP` | **52%** | **Descartar (`Hard Stop`).** La experiencia (0–2 años) e ir solo los miércoles a Madrid encajan bien, pero tiene **dos bloqueos críticos**: exige comunicarse *"siempre en inglés, a nivel de trabajo diario con varios países"* (choca con nivel B1) y advierte explícitamente que es un rol **funcional *"sin tareas de desarrollo / sin programar"***, desaprovechando el perfil técnico. |
| **[Data Engineer – Juego y Apuestas](https://www.rebai.ai/talento/data-engineer-juego-apuestas/)** | **> 4 años** | Madrid · Híbrido | `Azure Data Factory`, `Databricks`, `PySpark`, `Delta Lake`, `Python`, `SQL` | **45%** | **Descartar.** Pide perfil senior (+4 años) y dominio profundo del ecosistema **Azure + Databricks + PySpark**, distinto del stack cloud principal (`GCP / BigQuery / Dataform`). |
| **[Lead Solutions Architect – Data & IA](https://www.rebai.ai/talento/lead-solutions-architect/)** | **≥ 5 años** (2–3 liderando) | Madrid · Híbrido (**lunes en oficina**, resto según proyecto) | Arquitectura Cloud, `Agentes`, `RAG`, `CI/CD`, `MCP`, `Claude Code` | **35%** | **Descartar por seniority**, pero **clave estratégica**: revela el stack interno real del CTO de rebAI. |
| **[Esp. Gobierno del Dato (Senior) – Retail](https://www.rebai.ai/talento/data-governance-retail/)** | **> 5 años** | S.S. de los Reyes (Madrid) · Híbrido (1–2 días/sem) | `Data Governance`, `GCP`, `Dataplex`, `Data Catalog` | **30%** | **Descartar.** Puesto senior (+5 años) puro de gobierno del dato. |

---

## 3. Conclusión estratégica: ¿Merece la pena rebAI?

1. **Para las 6 ofertas publicadas → NO (no se añaden a [tracker.json](./tracker.json)):**
   * En [tracker.json](./tracker.json) ya existen vacantes abiertas muy superiores en encaje real (**95%–98%**), como **NTT DATA** (*Junior Agentic AI Engineer*, 0 años, MCP + Harness, sedes en Valladolid/León/Madrid), **Taptap Digital** (*Entry-Level AI & Automation*, MCP + Harness y *"English B1 is enough"*) o **SOTEC** (*Python Junior 100% Remoto*). Invertir tiempo en las 6 vacantes de cliente de rebAI tiene peor retorno.

2. **Para una Candidatura Espontánea / Contacto Directo a su equipo interno → SÍ, hay un ángulo oculto muy potente (si se acuerda remoto o 1 día/semana en Madrid):**
   * Al leer entre líneas la oferta interna del CTO (*Lead Solutions Architect*) y su evento *Al Grano*, se observa que **dentro de casa** rebAI está construyendo `rebDev`, `rebGov` y `rebForms` usando piezas diferenciales alineadas con el perfil, y en `#team` ya contratan perfiles Junior:
     * **Ingeniería Agéntica + MCP:** Valoran literalmente **`Claude Code, MCP, LangGraph, evaluación de agentes`** — exactamente lo trabajado en **HORSE Technologies** (*agent harnesses*, *loop engineering* y **MCP**).
     * **Datos en GCP:** Trabajan mucho con **`BigQuery` + `Looker` + `dbt/Dataform` + `Python`** (stack exacto de HORSE).
     * **Modernización de *Legacy* con IA (`rebForms`):** Haber trabajado código empresarial clásico (**SAP ABAP** en FDS/DXC, **.NET/C# + SQL Server** en Craftelier y **Java/Spring Boot**) junto con agentes de IA en **Python/Go** es un perfil poco común en un junior para su fábrica de conversión de sistemas legacy.
     * **Viabilidad logística:** Su oficina está junto a **Méndez Álvaro** (conexión directa en Cercanías desde Chamartín tras 1h de AVE desde Valladolid). Un formato de **1 día presencial a la semana** (como el lunes de su oferta interna o el miércoles de su oferta junior) es asumible sin mudanza.

### Próximos pasos posibles
* **Opción A:** Dejar rebAI fuera del tracker por ahora y centrar esfuerzo en las vacantes del **95–98%** ya detectadas.
* **Opción B:** Preparar un **mensaje corto y quirúrgico de contacto directo / candidatura espontánea** dirigido a **Pedro Santos** (CTO) y a **María Conde / Ana Hernández** (*Data & AI Recruiters* de rebAI), enfocado exclusivamente en un rol **Junior AI / Agentic & Data Engineer interno** (`MCP + Agent Harnesses + BigQuery/Dataform + Legacy Modernization`) con modalidad remota o híbrida de 1 día/semana en Madrid.
