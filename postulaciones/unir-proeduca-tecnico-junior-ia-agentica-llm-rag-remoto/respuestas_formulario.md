# Guía de Postulación y Respuestas Listas — UNIR · Grupo PROEDUCA (`Técnico/a Informático/a Junior – IA Agéntica`)

- **URL de la oferta:** https://trabajaconnosotros.unir.net/jobs/8487542-tecnico-informatico-junior-para-desarrollo-de-soluciones-de-ia-agentica
- **URL directa del formulario Teamtailor:** https://trabajaconnosotros.unir.net/jobs/8487542-tecnico-informatico-junior-para-desarrollo-de-soluciones-de-ia-agentica/applications/new
- **Archivos listos en esta carpeta para adjuntar:**
  - **Subir currículum (`*Obligatorio`):** `Diego_de_la_Fuente_Alonso_CV_UNIR_IA_Agentica.pdf` *(alternativa editable Word ATS: `Diego_de_la_Fuente_Alonso_CV_UNIR_IA_Agentica.docx`)*
  - **Archivos adicionales (`Opcional`):** `Diego_de_la_Fuente_Alonso_Carta_Presentacion_UNIR.pdf`

---

## 1. Respuestas Exactas Campo por Campo para el Formulario Oficial (`Teamtailor`)

| Nº | Campo en el formulario de UNIR | Carácter | Respuesta exacta a marcar / pegar |
| :-: | :--- | :---: | :--- |
| **1** | **PDI - ¿Resides en España?** | `*Obligatorio` | **Sí** |
| **2** | **PDI - ¿Has colaborado o estás colaborando con UNIR?** | Opcional | **No** |
| **3** | **PDI - ¿Has finalizado algún estudio en UNIR?** | `*Obligatorio` | **No** |
| **4** | **¿Estarías interesado en una posición temporal asociada al proyecto?** | `*Obligatorio` | **Sí** |
| **5** | **PDI - ¿Cuál es tu disponibilidad para colaborar con nosotros?** | Opcional | **Jornada Completa** |
| **6** | **Expectativa salarial (A)** *(permite marcar varios checkboxes)* | Opcional | Marcar **`22.000 a 24.000`** y **`25.000 a 30.000`** *(rango calibrado para perfil Junior 0–2 años en proyecto I+D universitario 100% remoto)* |
| **7** | **Nombre** | `*Obligatorio` | `Diego` |
| **8** | **Apellidos** | `*Obligatorio` | `de la Fuente Alonso` |
| **9** | **Correo electrónico** | `*Obligatorio` | `diegodelafuentealonso@gmail.com` |
| **10** | **Teléfono** *(prefijo `España +34`)* | `*Obligatorio` | `626687179` *(o `+34 626 68 71 79`)* |
| **11** | **Subir currículum** | `*Obligatorio` | Subir `Diego_de_la_Fuente_Alonso_CV_UNIR_IA_Agentica.pdf` |
| **12** | **Archivos adicionales** | Opcional | Subir `Diego_de_la_Fuente_Alonso_Carta_Presentacion_UNIR.pdf` |
| **13** | **Carta de motivación** | Opcional | Pegar el bloque de texto limpio del **Apartado 2** de abajo |
| **14** | **Consentimiento tratamiento de datos Grupo PROEDUCA (futuras vacantes)** | Opcional | **Marcar casilla** *(recomendado: UNIR abre periódicamente proyectos PDI/IT remotos de datos e IA)* |

> **Recordatorio de control humano:** Revisa todas las casillas y los archivos adjuntos antes de pulsar el botón final de envío en el navegador.

---

## 2. Texto Listo para Copiar y Pegar en el Campo «Carta de motivación» (`Copy-paste`)

*(Texto plano sin formato Markdown ni negritas, calibrado para lectura directa dentro del panel de reclutamiento de Teamtailor):*

```text
Estimado equipo investigador y de selección de UNIR:

Presento mi candidatura al puesto de Técnico Informático Junior para el desarrollo de soluciones de IA Agéntica. Cuento con el Curso de Especialización en Inteligencia Artificial y Big Data junto con las titulaciones superiores DAW y DAM, y actualmente trabajo en HORSE Technologies investigando y desarrollando soluciones con agentes de IA en Python, integrando modelos de lenguaje (OpenAI, Claude y Gemini), arquitecturas RAG con vectorización de contexto, llamadas a funciones, control de bucles de ejecución (agent harnesses y loop engineering, base directamente equivalente a flujos agénticos como LangGraph) y conexión estandarizada de herramientas externas mediante Model Context Protocol (MCP) sobre el ecosistema de Google Cloud (BigQuery, Dataform y Looker).

Previamente diseñé, implementé y aseguré servicios backend y endpoints de APIs REST en Python (y portales en Spring Boot) en el Ayuntamiento de Roperuelos del Páramo, trabajé con bases de datos relacionales SQL Server y .NET en Craftelier, y ejecuté procesos rigurosos de validación y paso entre entornos DEV, QAS y PRD en FDS (DXC Technology).

Aunque no provengo específicamente de auditoría de ciberseguridad, me motiva enormemente profundizar junto a vuestro equipo senior en el estado del arte de auditoría asistida por IA y mitigación de riesgos en sistemas RAG y LLMs (como prompt injection o exposición no deseada de contexto). Cuento con disponibilidad a jornada completa en remoto para incorporarme al proyecto tras un preaviso estándar de 15 días naturales.

Muchas gracias por valorar mi perfil. Un cordial saludo,
Diego de la Fuente Alonso | (+34) 626 68 71 79 | diegodelafuentealonso@gmail.com
```

---

## 3. Guion Rápido de Defensa para la Primera Entrevista con el Equipo Investigador

### A. Experiencia con Agentes de IA, RAG, OpenAI y `LangGraph`
```text
En HORSE Technologies desarrollo soluciones agénticas reales en Python conectando modelos de OpenAI, Claude y Gemini mediante arquitecturas RAG con vectorización de contexto y el estándar Model Context Protocol (MCP) para exponer herramientas y consultas a datos de forma controlada. A nivel de orquestación he implementado nuestros propios agent harnesses y bucles de razonamiento (loop engineering) gestionando estado, parada y validación de herramientas; esa arquitectura es conceptualmente idéntica al modelo de nodos, aristas y estado compartido de LangGraph, por lo que trabajar con LangGraph en vuestros prototipos me resulta completamente natural.
```

### B. Cómo abordarías riesgos como *prompt injection* o *data leakage* en un prototipo RAG de auditoría
```text
Aunque no vengo del mundo de la auditoría de ciberseguridad pura y tengo muchas ganas de aprender esa parte metodológica con vuestro equipo senior, desde la ingeniería de agentes aplico tres controles prácticos que trasladaría desde el primer día: separar estrictamente las instrucciones del sistema del contenido recuperado de documentos no confiables en el pipeline RAG, limitar por esquema y menor privilegio qué herramientas o endpoints API puede invocar el agente (algo que MCP facilita mucho), y añadir pasos deterministas de validación antes de dar por buena una salida del modelo.
```

### C. Pregunta recomendada para hacer al final de la entrevista
> *"En los prototipos de auditoría asistida por IA del proyecto, ¿los agentes van a trabajar principalmente analizando evidencias documentales estáticas mediante RAG (normativas, políticas, informes técnicos), o también se prevé que consulten configuraciones vivas de sistemas a través de APIs?"*
