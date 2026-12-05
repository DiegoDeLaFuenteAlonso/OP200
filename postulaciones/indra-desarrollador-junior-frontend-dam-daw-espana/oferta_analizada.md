# Análisis de Oferta — Desarrollador/a Junior Web / Front-End | Indra Group

- **Empresa:** Indra Group (compañía líder en Defensa, Aeroespacial y Tecnologías Digitales / Minsait con más de 50.000 profesionales, certificada *Top Employer*; centros tecnológicos de referencia en **Valladolid**, **León** y **Madrid**)
- **Puesto:** Desarrollador/a Junior Front-end (Área: *Desarrollo de Soluciones* · Ref. `978245155`)
- **Modalidad y Ubicación:** España (`ES`) · Modalidad marcada como *Indiferente / Autonomía y Flexibilidad* en ficha oficial, con sedes operativas clave en **Valladolid**, **León** y **Madrid** (alineación directa con `perfil/preferencias.json`: híbrido/presencial en Valladolid o León, híbrido en Madrid o teletrabajo flexible)
- **Retribución y Condiciones:** Contrato estable a largo plazo · Retribución competitiva + planes de compensación flexible + plan de carrera adaptado + formación continua en **Open University** y **Udemy for Business** (+6.000 cursos) + descuentos corporativos *(banda orientativa de entrada Junior FP/Grado en Indra España: `20.000 € – 23.000 € Bruto/año`)*
- **Enlace de la oferta:** https://careers.indragroup.com/job/Desarrolladora-Junior-Front-end/978245155/ *(HTTP 200 activa verificada el 28/11/2026)*
- **Enlace directo de inscripción (SAP SuccessFactors):** https://careers.indragroup.com/talentcommunity/apply/978245155/?locale=es_ES
- **Experiencia requerida:** **`0 años` / Recién titulados** (*en texto: «personas recién tituladas en formaciones profesionales de DAM o DAW»; en metadato lateral: «Menos de 2 años de experiencia»*)
- **Idiomas:** Español + **Inglés B2** en requisitos *(con matiz expreso en las fases del proceso: «pruebas de competencias psicológicas e inglés (si es necesario)»)*
- **Match Global Estimado:** **90 %**

---

## 1. Diagnóstico ATS (`ats-detective`) — SAP SuccessFactors

- **Estado:** **Confirmado desde el código fuente y URL del portal** (`careers.indragroup.com` sirve recursos desde `//rmkcdn.successfactors.com/f9c6af83/...`, cookies obligatorias `SAPasserviceprovider` y flujo `/talentcommunity/apply/978245155/?locale=es_ES` -> **SAP SuccessFactors Recruiting Marketing / RCM**).
- **Reglas específicas aplicadas a este paquete (*Legacy Enterprise ATS*):**
  1. **Coincidencia literal de términos verificables:** Inclusión exacta de las titulaciones citadas en la oferta (`CFGS DAM`, `CFGS DAW`, `Desarrollo de Aplicaciones Web`, `Desarrollo de Aplicaciones Multiplataforma`) y de las tecnologías reales del candidato (`HTML`, `CSS`, `JavaScript`, `TypeScript`, `Spring Boot`, `APIs REST`).
  2. **Fechas canónicas `Mes YYYY`:** Todas las etapas laborales usan meses completos en texto (`Julio 2026 – Actualidad`, `Febrero 2026 – Junio 2026`, etc.) para evitar errores de cálculo de antigüedad en el parser de SuccessFactors.
  3. **Estructura limpia de 1 columna y cabeceras estándar:** `PERFIL PROFESIONAL`, `COMPETENCIAS TÉCNICAS`, `EXPERIENCIA LABORAL` y `EDUCACIÓN Y FORMACIÓN`, sin tablas, columnas múltiples ni cuadros de texto.
  4. **Doble formato `.docx` + `.pdf`:** Se entrega `.docx` nativo para que el asistente de perfil de SAP SuccessFactors autoinserte los campos sin errores de transcripción, más `.pdf` de **1 página A4 justificada** como documento visual para el equipo técnico.

---

## 2. Desglose de Requisitos vs. Evidencia Real (`perfil/master_cv.md`)

| Requisito de Indra Group | Categoría | Evidencia Real Verificable (`master_cv.md` / `preferencias.json`) | Nivel de Encaje |
| :--- | :--- | :--- | :---: |
| **Recién titulado/a en CFGS DAM o DAW (o Grado IT / Máster programación)** | Imprescindible | **Doble cumplimiento literal:** Recién titulado en **CFGS Desarrollo de Aplicaciones Web (DAW)** en *IES San Andrés (2025 – 2026)* + **CFGS Desarrollo de Aplicaciones Multiplataforma (DAM)** en *IES San Andrés (2022 – 2024)* + **Curso de Especialización en IA y Big Data** *(2024 – 2025)* | Exacto (100 %) |
| **Conocimiento orientado al desarrollo front (`HTML`, `CSS`, `JavaScript`, `TypeScript`)** | Imprescindible | Formación reglada reciente en desarrollo web cliente-servidor en **CFGS DAW (2025–2026)** con **HTML, CSS, JavaScript y TypeScript**, sumada a construcción profesional de **plataformas y portales web interactivos** en el **Ayto. de Roperuelos del Páramo** | Exacto |
| **Integración cliente-servidor, aplicaciones interactivas e interfaces de usuario** | Core técnico | **Ayto. de Roperuelos del Páramo** (2023 y 2024): portales web interactivos con **Spring Boot (Java)** y **APIs REST en Python**. **Craftelier** (2024): módulos móviles en **Android (Kotlin)** y escritorio en **C# (.NET)**. **HORSE Technologies** (2026–act.): herramientas internas (**Python / Go**) y cuadros de mando interactivos en **Looker (LookML)** | Diferencial |
| **Frameworks SPA (`Angular`, `React`)** | Valorable / Conocimiento Front | La vacante pide *«Conocimiento orientado al desarrollo front»* para perfiles **recién titulados (0 años)**. No consta experiencia productiva comercial en `Angular` ni `React` en `master_cv.md`; se aborda con transparencia apoyándose en la base `HTML/CSS/JS/TS` (DAW 2026) y arquitectura web MVC/REST | Gap parcial honesto |
| **Motivación tecnológica, trabajo en equipo y metodologías de gran consultora** | Imprescindible | Experiencia real en **FDS, a DXC Technology Company** validando y promocionando entregas entre entornos corporativos (`DEV -> QAS -> PRD`), además del trabajo colaborativo actual en **HORSE Technologies** (Valladolid) e integración pionera de **agentes de IA y MCP** | Exacto |
| **Nivel de inglés B2** | Requisito ficha (*«si es necesario»*) | **Inglés B1 real** (`master_cv.md`): capacidad técnica de lectura de documentación oficial, especificaciones y comunicación escrita, en progresión activa hacia B2 | Gap parcial honesto |

---

## 3. Estrategia Honesta de Mitigación de Gaps (`No Fabrication` & `claim-check`)

1. **`Angular` y `React` sin inflar experiencia laboral**:
   - **Regla anti-invención:** No se atribuye el uso de `Angular` ni `React` a ninguna empresa del historial (`HORSE Technologies`, `FDS/DXC`, `Ayuntamiento de Roperuelos del Páramo` ni `Craftelier`).
   - **Defensa ganadora:** Al tratarse de una convocatoria oficial para **recién titulados de CFGS DAM/DAW**, Diego destaca frente a otros candidatos sin experiencia porque ya ha puesto software web e interfaces en manos de usuarios reales (**portales web interactivos con Spring Boot**, **APIs REST en Python**, **interfaces móviles en Kotlin/Android**, **aplicaciones .NET/C#** y **dashboards en Looker**), llega con los fundamentos de **HTML, CSS, JavaScript y TypeScript** recién consolidados en **DAW (2026)** y puede especializarse rápidamente en el framework corporativo del proyecto (**Angular o React**) aprovechando **Open University y Udemy for Business**.
2. **Inglés `B1` real frente al `B2` indicado en el anuncio**:
   - **Regla anti-invención:** Tanto el CV como la carta y las respuestas de formulario declaran exclusivamente **Nivel B1** (lectura técnica y comunicación escrita).
   - **Contexto favorable:** El propio anuncio de Indra matiza que la prueba de inglés se realiza *«si es necesario»* según la adscripción de proyecto (muchos proyectos nacionales de Defensa, Seguridad y Sector Público en Valladolid, León y Madrid operan en español con documentación técnica en inglés, terreno donde el B1 técnico de Diego rinde con solvencia).
3. **Arraigo directo en sedes estratégicas de Indra Group (`Valladolid` y `León`)**:
   - Diego reside actualmente en **Valladolid** (trabajando en HORSE Technologies) y se tituló en **DAW y DAM en León** (*IES San Andrés*, trabajando además dos etapas en la provincia de León). Esto ofrece a Atracción de Talento de Indra encaje local inmediato y estable a largo plazo en sus centros de **Valladolid** o **León**, además de disponibilidad para modalidad **híbrida en Madrid** o teletrabajo.
