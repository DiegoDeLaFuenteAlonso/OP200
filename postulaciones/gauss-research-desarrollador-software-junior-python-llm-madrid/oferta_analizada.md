# Análisis de Oferta — Desarrollador/a de Software Junior (Python & LLMs) | Gauss Research SL

- **Empresa:** Gauss Research SL (*Gauss International Consulting S.L.*, empresa de base tecnológica con sede en C/ Santiago 12, Alcalá de Henares, Madrid; especializada en ciencia aplicada, modelización climática/energética y herramientas propias de datos e IA para administraciones públicas, PNUD y Agencia Europea de Medio Ambiente; web corporativa: https://www.gauss-int.com)
- **Puesto:** Desarrollador/a de Software Junior (Python, LLMs, APIs & Flujos de Datos)
- **Modalidad y Ubicación:** Alcalá de Henares (Madrid) · Jornada completa *(modalidad presencial/híbrida no detallada en el anuncio: consultar porcentaje de teletrabajo en la primera toma de contacto según `perfil/preferencias.json`)*
- **Retribución y Condiciones:** **21.000 € – 27.000 € Bruto/año** · 25 días laborables de vacaciones + tickets restaurante · Contrato por proyecto / obra o servicio (según ficha Tecnoempleo)
- **Enlace oferta y formulario de inscripción:** https://www.tecnoempleo.com/desarrollador-software-junior-gauss-research/python-llm/rf-ac8d182f52fbd3200e4d *(HTTP 200 activa verificada el 28/11/2026; publicada el 27/11/2026)*
- **Experiencia requerida:** **Sin experiencia previa requerida (`0 años`)** · Formación mínima en ficha: Grado Medio; en texto: Formación superior en informática o titulación técnica
- **Idiomas:** Español alto + literalmente *"inglés suficiente para leer documentación técnica"* (**encaje 100% exacto con el nivel B1 real de Diego**)
- **Match Global Estimado:** **96 %**

---

## 1. Desglose de Requisitos (Must-Haves & Nice-to-Haves) vs. Perfil Real

| Requisito de Gauss Research SL | Categoría | Evidencia Real Verificable (`perfil/master_cv.md`) | Nivel de Encaje |
| :--- | :--- | :--- | :---: |
| **Buena base en Python (componentes, utilidades y APIs; leer, modificar y depurar código)** | Imprescindible | **HORSE Technologies** (Jul 2026–act.): automatización de flujos ETL y desarrollo de herramientas de software interno en **Python** (y Go). **Ayto. de Roperuelos del Páramo** (2023 y 2024): diseño, implementación y aseguramiento de servicios backend y **APIs REST en Python** | Exacto |
| **Haber integrado un LLM desde código en proyecto académico, personal o profesional** | Imprescindible | **HORSE Technologies**: desarrollo práctico en producción de **agentes de IA**, *agent harnesses*, *loop engineering*, llamadas a funciones (*tool calling*) e integración programática de LLMs (**Claude, Gemini, OpenAI**) con sistemas y datos mediante **Model Context Protocol (MCP)** | Exacto |
| **Automatizar ingesta, limpieza y validación de datos + SQL** | Core del puesto + Valorable | **HORSE Technologies**: pipelines ETL automatizados en **Python**, consultas avanzadas en **Google BigQuery** y modelado declarativo con dependencias y **pruebas de calidad de datos en Dataform**. **Craftelier**: consultas avanzadas y procedimientos almacenados en **SQL Server (SSMS)** | Exacto |
| **Formación superior en informática o titulación técnica** | Imprescindible | **Curso de Especialización en Inteligencia Artificial y Big Data** (2024–2025) + doble titulación superior oficial **CFGS DAW** (2025–2026) y **CFGS DAM** (2022–2024) en IES San Andrés | Exacto |
| **Git e inglés suficiente para leer documentación técnica** | Imprescindible | Español nativo + **Inglés B1** con práctica diaria de lectura de documentación técnica, especificaciones de APIs y repositorios, más control de entregas entre entornos `DEV -> QAS -> PRD` (**FDS, a DXC Technology Company**) | Exacto |
| **Recuperación aumentada (RAG) y visualización de datos** | Muy valorable | Competencia verificada en **arquitecturas RAG y vectorización de contexto** (`master_cv.md`), más diseño y publicación en producción de cuadros de mando operativos/analíticos en **Looker (LookML)** en HORSE Technologies | Exacto |
| **Software orientado a administraciones públicas y equipos técnicos** | Contexto de negocio | Dos etapas reales desarrollando portales web (**Spring Boot**) y **APIs REST en Python** para una administración pública (**Ayuntamiento de Roperuelos del Páramo**), más herramientas internas para equipos de ingeniería en HORSE | Diferencial |
| **FastAPI en concreto (frente a otras APIs REST en Python)** | Valorable | Experiencia real diseñando e implementando **APIs RESTful en Python** y **Spring Boot (Java)**; `master_cv.md` no cita explícitamente `FastAPI`, por lo que se mantiene redacción honesta (*APIs REST en Python*) | Equivalencia directa |
| **Inferencia en servidores propios (`Ollama`, `Hugging Face`, `vLLM`) + despliegue en `Linux` y `Docker`** | Tareas con apoyo / Valorable | Integración desacoplada de LLMs por código/API y disciplina de paso entre entornos (`DEV`, `QAS`, `PRD`); **sin administración productiva previa declarada en `Docker`, servidores `Linux` ni motores locales como `Ollama`/`vLLM`** | Gap parcial honesto |

---

## 2. Estrategia Honesta de Mitigación de Gaps (`No Fabrication` & `claim-check`)

1. **Inferencia local (`Ollama`, `vLLM`, `Hugging Face`) frente a APIs de LLMs + MCP**:
   - **Regla anti-invención:** Ni el CV ni la carta afirman haber desplegado `Ollama`, `vLLM` o `Hugging Face` en producción.
   - **Posicionamiento honesto:** La oferta pide literalmente *"Haber integrado un LLM desde código en algún proyecto académico, personal o profesional (Ollama, Hugging Face, vLLM, una API local o similar)"*. Diego supera el listón de un perfil sin experiencia porque integra LLMs desde código **en entorno profesional real** (HORSE Technologies), construyendo bucles de ejecución (*loop engineering*), *tool calling*, arquitecturas **RAG** y conectores **MCP** desacoplados del proveedor del modelo (adaptables de forma inmediata a endpoints locales compatibles con OpenAI como `vLLM` u `Ollama`).
2. **`FastAPI`, `Docker` y servidores `Linux`**:
   - **Regla anti-invención:** No se listan `FastAPI`, `Docker` ni `Linux` como tecnologías dominadas en el CV ni en la carta.
   - **Posicionamiento honesto:** La vacante indica *"Apoyar el despliegue en servidores Linux y contenedores"* y sitúa `FastAPI`, `Docker` y `Linux` en la sección *"Valoraremos"* para un puesto **Sin Experiencia**. En entrevista se defiende desde la base sólida ya demostrada en **APIs REST en Python**, **Spring Boot**, **Go** y promoción controlada entre entornos `DEV`, `QAS` y `PRD` en FDS (DXC Technology).
3. **Modalidad en Alcalá de Henares y Banda Salarial (`21.000 € – 27.000 €`)**:
   - Posicionarse en la parte media-alta de la banda (**`24.000 € – 27.000 €` brutos/año**), plenamente justificada por aportar ya experiencia real en HORSE Technologies, FDS/DXC, Craftelier y Ayto. de Roperuelos del Páramo frente a un puesto ofertado para 0 años.
   - En la primera llamada con Gauss Research, confirmar su esquema de trabajo híbrido/flexible en Alcalá de Henares para asegurar encaje óptimo con las preferencias de desplazamiento de Diego.
