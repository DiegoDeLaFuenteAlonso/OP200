# Respuestas Listas para Formulario Viterbit y Entrevista — Krell Consulting (`Agentic Software Engineer (AWS)`)

- **URL de la oferta:** `https://krell-consulting.viterbit.site/agentic-software-engineer-aws-wXYmcqXMAFm8/`
- **Enlace directo al formulario (Viterbit):** `https://krell-consulting.viterbit.site/agentic-software-engineer-aws-wXYmcqXMAFm8/apply/`

> **Alertas críticas de interfaz detectadas en el HTML del formulario Viterbit (revisar antes de pulsar `Enviar candidatura`):**
> 1. **Teléfono (`apply[phone]`):** El selector internacional viene con **Francia (`FR`) por defecto**. Cambia manualmente la bandera a **España (`+34`)** antes de escribir `626 68 71 79`.
> 2. **Nivel de INGLES (`apply_questions_6afab73694d94b323c168cb0`):** El formulario trae **`C2 - Experto` marcado por defecto (`checked="checked"`)**. Desmárcalo y selecciona explícitamente **`B1 - Intermedio`**.
> 3. **País y Ciudad:** Selecciona **`España`** en `País` para que cargue por AJAX la lista española en `Ciudad` y elige **`Valladolid`** (ciudad actual; en la pregunta 3 se aclara disponibilidad híbrida en Madrid).
> 4. **Adjunto único (`Curriculum *`):** El formulario solo admite **1 archivo** (máx. 5 MB). Sube `Diego_de_la_Fuente_Alonso_CV_Krell_Agentic_Software_Engineer.pdf` (conserva `Diego_de_la_Fuente_Alonso_Carta_Presentacion_Krell_Consulting.pdf` y la versión `.docx` listas por si RRHH los solicita por correo).

---

## 1. Campos de Contacto y Adjunto en Viterbit

- **Nombre \*:** `Diego`
- **Apellido(s) \*:** `de la Fuente Alonso`
- **Email \*:** `diegodelafuentealonso@gmail.com`
- **Teléfono \*:** Seleccionar bandera **España (`+34`)** → `626 68 71 79`
- **País \*:** `España`
- **Ciudad \*:** `Valladolid` *(tras cargar el selector de España)*
- **Curriculum \*:** Adjuntar `Diego_de_la_Fuente_Alonso_CV_Krell_Agentic_Software_Engineer.pdf`
- **Casilla obligatoria (`apply[terms]`):** Marcar autorización RGPD de cesión de datos CV antes de pulsar manualmente **`Enviar candidatura`**.

---

## 2. Respuestas Exactas (Copy-Paste) a las 4 Preguntas Obligatorias

### Pregunta 1 (`*`): `Rango salarial para esta oferta`
**Respuesta recomendada *(Copy-paste)*:**
```text
26.000 € - 30.000 € brutos/año (flexible según proyecto, modalidad híbrida y plan de evolución)
```
*(Variante corta numérica si prefieres formato escueto: `26.000 - 30.000 € brutos/año`)*

---

### Pregunta 2 (`*`): `Nivel de INGLES`
**Opción exacta a marcar (radio button):**
- [ ] `C2 - Experto` *(¡Viene marcada por defecto en la web! Desmarcar)*
- [ ] `C1 - Avanzado`
- [ ] `B2 - Intermedio Alto`
- [x] **`B1 - Intermedio`** *(Marcar esta opción: coincide exactamente con `perfil/master_cv.md`)*

---

### Pregunta 3 (`*`): `Lea bien la oferta por favor`
**Respuesta lista *(Copy-paste)*:**
```text
He leído íntegramente la oferta y confirmo encaje y disponibilidad para trabajar en modalidad híbrida en Madrid (resido actualmente en Valladolid, con preaviso estándar de 15 días naturales). Aporto base sólida en Python, experiencia real diseñando agentes de IA, agent harnesses e integraciones mediante APIs y MCP en HORSE Technologies, y alta capacidad de aprendizaje y base cloud en Google BigQuery/Dataform para operar rápidamente sobre AWS (Bedrock, Lambda, ECS).
```

---

### Pregunta 4 (`*`): `¿Has desarrollado agentes de IA o has trabajado con aplicaciones basadas en LLMs?`
**Respuesta lista *(Copy-paste)*:**
```text
Sí. Actualmente en HORSE Technologies (Jul. 2026 - actualidad) investigo y desarrollo soluciones con agentes de Inteligencia Artificial implementando arquitecturas agent harness, patrones de loop engineering y orquestación de tareas complejas, conectando los agentes con sistemas internos mediante APIs y el estándar Model Context Protocol (MCP). Trabajo con modelos como Claude, Gemini y OpenAI, tool calling y arquitecturas RAG/vectorización en Python y Go, además de contar con el Curso de Especialización en Inteligencia Artificial y Big Data.
```

---

## 3. Guion Breve para Llamada de Selección / Entrevista Técnica con Krell

### 1. Presentación y salto desde GCP/BigQuery + Python/MCP a AWS (`Bedrock`, `Lambda`, `ECS`)
> "En HORSE Technologies construyo agentes de IA en Python y Go usando patrones de *agent harness*, *loop engineering* y conectores MCP para integrarlos con sistemas corporativos, además de operar pipelines y modelos declarativos sobre cloud (Google BigQuery y Dataform). Aunque en mi historial laboral no he trabajado directamente en producción con AWS, la arquitectura que pide Krell se apoya exactamente en los mismos principios: orquestar modelos como Claude y *tool calling* sobre Amazon Bedrock con permisos acotados y supervisión humana, desacoplar herramientas en funciones Lambda y desplegar servicios o conectores MCP en contenedores ECS. Mi foco está en aprender el detalle operativo de esos tres servicios de forma inmediata sobre una base de Python y agentes que ya domino."

### 2. Uso diario de agentes de código, especificaciones claras y criterio de revisión
> "Trabajo con modelos frontera (Claude, Gemini y OpenAI) y considero clave no aceptar código generado sin validarlo. Mi enfoque parte de bajar los requisitos funcionales a especificaciones claras y acotadas (entradas, salidas, permisos y casos límite), revisar la lógica resultante, apoyarme en flujos monitorizados en Python y validaciones de calidad de datos, y promover cambios de forma controlada como ya hacía entre entornos DEV, QAS y PRD en FDS (DXC Technology)."

### 3. Disponibilidad, ubicación híbrida Madrid y nivel de inglés (`B1`)
> "Actualmente trabajo en Valladolid y tengo total disponibilidad para trasladarme/operar en modalidad híbrida en Madrid con un preaviso estándar de 15 días naturales. Mi nivel de inglés es B1, suficiente para leer documentación técnica oficial, SDKs de modelos/cloud y especificaciones sin dificultad."
