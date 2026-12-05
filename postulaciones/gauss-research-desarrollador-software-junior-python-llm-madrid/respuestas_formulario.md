# Guía de Postulación y Respuestas Listas — Gauss Research SL (`Desarrollador/a de Software Junior · Python & LLMs`)

- **Portal de inscripción oficial:** https://www.tecnoempleo.com/desarrollador-software-junior-gauss-research/python-llm/rf-ac8d182f52fbd3200e4d
- **Archivos a subir / tener listos en esta carpeta:**
  - CV PDF (1 página A4): `Diego_de_la_Fuente_Alonso_CV_Gauss_Research_Python_LLM.pdf`
  - CV Word ATS (alternativo si Tecnoempleo pide actualizar CV en `.docx`): `Diego_de_la_Fuente_Alonso_CV_Gauss_Research_Python_LLM.docx`
  - Carta de Presentación PDF (1 página A4): `Diego_de_la_Fuente_Alonso_Carta_Presentacion_Gauss_Research.pdf`

---

## 1. Texto listo para el cuadro «Carta de presentación / Mensaje a la empresa» en Tecnoempleo

*(Tecnoempleo permite adjuntar o pegar una carta breve al inscribirse en la oferta. Este bloque resume tu encaje exacto en menos de 1.100 caracteres, sin negritas artificiales):*

```text
Estimado equipo de Gauss Research:

Presento mi candidatura al puesto de Desarrollador/a de Software Junior (Python, APIs, flujos de datos y LLMs). Actualmente trabajo en HORSE Technologies automatizando pipelines ETL de ingesta y transformación en Python, integrando modelos de lenguaje y agentes de IA desde código (arquitecturas RAG, vectorización de contexto, tool calling y conectores Model Context Protocol — MCP conectados a bases de datos SQL) y creando cuadros de mando analíticos en Looker sobre BigQuery y Dataform.

Previamente diseñé e implementé APIs REST en Python y aplicaciones web para una administración pública (Ayuntamiento de Roperuelos del Páramo), optimicé consultas en SQL Server (Craftelier) y gestioné despliegues controlados entre entornos DEV, QAS y PRD en FDS (DXC Technology). Cuento con el Curso de Especialización en Inteligencia Artificial y Big Data más DAW y DAM, e inglés técnico de lectura fluida (B1).

Me motiva mucho contribuir a transformar vuestros modelos de clima y energía en software estable. Disponibilidad en 15 días naturales.

Un cordial saludo,
Diego de la Fuente Alonso | (+34) 626 68 71 79
```

---

## 2. Respuestas listas para preguntas de filtrado (Tecnoempleo / Primera llamada técnica)

### A. ¿Qué experiencia tienes programando en Python y creando APIs? (*Copy-paste*)
```text
Trabajo a diario con Python en HORSE Technologies automatizando flujos ETL de extracción, limpieza y carga de datos y desarrollando utilidades de software interno, leyendo, refactorizando y depurando código modular. Además, durante dos etapas en el Ayuntamiento de Roperuelos del Páramo diseñé e implementé servicios backend y endpoints de APIs REST en Python (junto con aplicaciones web en Spring Boot) orientados a gestión en administración pública.
```

### B. ¿Has integrado algún LLM desde código? ¿Qué arquitectura o herramientas usaste? (*Copy-paste*)
```text
Sí, en entorno profesional real en HORSE Technologies. He implementado desde código en Python integraciones con modelos de lenguaje (Claude, Gemini y OpenAI), arquitecturas de recuperación aumentada (RAG) con vectorización de contexto, bucles controlados de ejecución y validación (agent harnesses y loop engineering) y conexión estandarizada con bases de datos y herramientas internas mediante Model Context Protocol (MCP). Al trabajar con clientes HTTP/JSON desacoplados del modelo, puedo adaptarme de inmediato a servidores de inferencia propios (como vLLM, Ollama o endpoints locales).
```

### C. Experiencia en ingesta, limpieza, validación de datos, SQL y visualización (*Copy-paste*)
```text
En HORSE Technologies desarrollo pipelines ETL automatizados en Python y aplico modelado declarativo con dependencias y pruebas automáticas de calidad y validación del dato en Dataform sobre Google BigQuery, además de construir cuadros de mando analíticos en Looker (LookML). Previamente en Craftelier trabajé en la optimización de consultas avanzadas y procedimientos almacenados sobre Microsoft SQL Server (SSMS).
```

### D. ¿Qué experiencia tienes con FastAPI, Docker y servidores Linux? (*Respuesta 100% honesta*)
```text
En APIs web he desarrollado endpoints REST en Python y servicios backend en Spring Boot (Java) y Go, por lo que trabajar con el tipado y enrutado de FastAPI me resulta muy directo. Respecto a despliegues, en FDS (DXC Technology) gestioné y validé el paso estructurado de entregas entre entornos DEV, QAS y PRD; aunque mi experiencia productiva principal no ha sido administrando servidores Linux ni contenedores Docker en producción, me manejo con soltura leyendo documentación técnica para apoyar en el empaquetado y despliegue junto al equipo.
```

### E. Formación académica e nivel de inglés (*Copy-paste*)
```text
Cuento con el Curso de Especialización en Inteligencia Artificial y Big Data (2024–2025), Técnico Superior en Desarrollo de Aplicaciones Web (DAW, 2025–2026) y Técnico Superior en Desarrollo de Aplicaciones Multiplataforma (DAM, 2022–2024). Español nativo e inglés nivel B1, con práctica diaria leyendo documentación oficial, repositorios y especificaciones técnicas en inglés.
```

### F. Expectativa salarial, disponibilidad y modalidad en Alcalá de Henares (*Copy-paste*)
```text
Mi expectativa salarial se sitúa entre 24.000 € y 27.000 € brutos anuales, dentro de la horquilla publicada en la oferta (21.000 € – 27.000 €) y acorde con la experiencia práctica que ya aporto en Python, flujos de datos e integración de LLMs. Mi disponibilidad de incorporación es de 15 días naturales de preaviso. Resido actualmente en Valladolid con disponibilidad para organizarme con el equipo de Alcalá de Henares, agradeciendo confirmar si contáis con esquema híbrido o flexible semanal.
```

---

## 3. Pregunta inteligente para hacerles tú al cierre de la primera entrevista

> *"He visto que combináis modelos científicos de emisiones y energía (para organismos como PNUD o la Agencia Europea de Medio Ambiente) con LLMs ejecutados en servidores propios: ¿actualmente el reto principal del equipo está más en estandarizar los flujos de ingesta/validación de datos públicos previos al modelo, o en exponer esos modelos mediante APIs y RAG verificable sin alucinaciones para los técnicos de las administraciones?"*
