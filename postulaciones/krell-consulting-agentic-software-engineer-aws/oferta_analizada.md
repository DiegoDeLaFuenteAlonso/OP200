# Análisis de Oferta — Agentic Software Engineer (AWS) | Krell Consulting

- **Empresa:** Krell Consulting (`Krell Consulting & Training, S.L.U.`)
- **Puesto:** Agentic Software Engineer (AWS) — Agentes de IA, APIs & MCP
- **Modalidad y Ubicación:** **Híbrido en Madrid** (`Madrid, Madrid, España`) · Contrato indefinido
- **Experiencia requerida:** **Sin experiencia** (*"Valoramos más la capacidad de aprender y la curiosidad técnica que los años de experiencia"*)
- **Salario publicado:** No especificado en la oferta (el formulario solicita rango salarial esperado)
- **ATS detectado (`ats-detective`):** **Viterbit** (`krell-consulting.viterbit.site`)
- **Enlace oferta:** https://krell-consulting.viterbit.site/agentic-software-engineer-aws-wXYmcqXMAFm8/ *(HTTP 200 activa verificada el 30/11/2026)*
- **Enlace formulario directo:** https://krell-consulting.viterbit.site/agentic-software-engineer-aws-wXYmcqXMAFm8/apply/ *(HTTP 200 activo; 4 preguntas obligatorias)*
- **Match Global Estimado:** **95 %**

---

## 1. Requisitos Clave vs. Evidencia Real (`perfil/master_cv.md`)

| Requisito / Función en Krell Consulting | Prioridad | Evidencia Real Verificable en `master_cv.md` | Encaje |
| :--- | :--- | :--- | :---: |
| **Diseñar y operar agentes de IA con herramientas, permisos y supervisión humana** | Imprescindible | **HORSE Technologies** (Jul 2026–act.): investigación y desarrollo de **agentes de IA**, implementación de arquitecturas ***agent harness***, patrones de ***loop engineering*** (control de ciclos de ejecución y razonamiento) y orquestación de tareas complejas; diseño de sistemas multi-agente y llamadas a funciones (*tool calling*) | Exacto |
| **Integración con sistemas empresariales mediante APIs y MCP** | Imprescindible | **HORSE Technologies**: conexión e integración de agentes de IA con sistemas de la compañía mediante el estándar **Model Context Protocol (MCP)** y APIs. **Ayto. de Roperuelos del Páramo**: diseño, implementación y aseguramiento de servicios backend y endpoints de **APIs REST en Python** | Exacto |
| **Base sólida en Python o TypeScript** | Imprescindible | **Python (avanzado)** en producción tanto en **HORSE Technologies** (utilidades/herramientas internas y flujos ETL automatizados) como en **Ayto. de Roperuelos del Páramo** (servicios backend y APIs REST); complementado con **Go**, **Java / Spring Boot**, **C# (.NET)**, **Kotlin** y **ABAP** | Exacto (vía Python) |
| **Evaluaciones, observabilidad, fiabilidad y trazabilidad de agentes** | Muy alta | Monitorización de flujos automatizados en **Python** y pruebas de calidad declarativas en **Dataform** (**HORSE Technologies**), control de pasos de ejecución en *loop engineering*, junto a validación y promoción controlada entre entornos **DEV, QAS, PRD** (**FDS, a DXC Technology Company**) | Fuerte |
| **Uso diario de agentes de código (desarrollo guiado por especificaciones, pruebas y revisión) y traducción de requisitos** | Muy alta | Desarrollo práctico con modelos frontera (**Gemini, Claude, OpenAI**), arquitecturas **RAG** y vectorización de contexto; traducción de requerimientos operativos/funcionales a especificaciones técnicas y software mantenido (**HORSE**, **FDS/DXC**, **Roperuelos**, **Craftelier**) | Exacto |
| **Conocimientos de AWS (`Bedrock`, `Lambda`, `ECS`)** | Alta | Sin experiencia laboral previa en AWS ni TypeScript en `master_cv.md`; base cloud real operando servicios de datos sobre **Google BigQuery** y **Dataform** (GCP) más despliegue entre entornos **DEV/QAS/PRD** | Gap honesto mitigable |
| **Formación e idiomas** | Estándar | **Curso de Especialización en IA y Big Data** (2024–2025) + doble titulación superior **DAW** (2025–2026) y **DAM** (2022–2024); **Español nativo** e **Inglés B1** (lectura técnica) | Exacto |

---

## 2. Reglas de Parseo ATS (Viterbit) y Trampas del Formulario

- **Parser de Viterbit (`Balanced`):** Admite `PDF` (recomendado para conservar maquetación de 1 página) y `DOCX`; admite solo **1 archivo adjunto** en el campo `Curriculum *` (no tiene campo extra para carta de presentación). Se recomienda subir el **CV en PDF** al formulario y conservar la Carta PDF lista para enviar por correo/LinkedIn si contacta el equipo de selección.
- **Trampas detectadas en `/apply/`:**
  1. El campo **Teléfono** viene preconfigurado con bandera de Francia (`data-phone-default-country="fr"`): cambiar manualmente a **España (`+34`)**.
  2. El selector de **Nivel de INGLES** trae **`C2 - Experto` marcado por defecto (`checked="checked"`)**: desmarcarlo y seleccionar **`B1 - Intermedio`**.
  3. El campo **País / Ciudad** carga las ciudades por AJAX al elegir España; seleccionar `Valladolid` (ciudad actual) y confirmar disponibilidad híbrida en Madrid en el texto de respuesta.

---

## 3. Estrategia Honesta de Mitigación de Gaps (`claim-check`)

1. **AWS (`Bedrock`, `Lambda`, `ECS`) — Cero invención:**
   - **Prohibición estricta:** No incluir `AWS`, `Bedrock`, `Lambda`, `ECS` ni `TypeScript` en `cv_spec.json` ni presentarlos como experiencia previa en la carta.
   - **Puente técnico honesto para carta, formulario y entrevista:** La oferta pide *"Python **o** TypeScript"* (Python está cubierto en producción) y *"conocimientos de AWS"* bajo la premisa literal *"Valoramos más la capacidad de aprender y la curiosidad técnica que los años de experiencia"*. La arquitectura que Diego ya implementa en **HORSE Technologies** (*agent harnesses*, *loop engineering*, *tool calling* y servidores/clientes **MCP** sobre APIs REST en Python) se traslada de forma directa al stack AWS objetivo: invocación de modelos Claude/fundacionales y *guardrails* mediante **Amazon Bedrock**, exposición de herramientas desacopladas en **AWS Lambda** y ejecución de agentes o conectores MCP de larga duración en contenedores **ECS**, con políticas IAM de mínimo privilegio y supervisión humana (*human-in-the-loop*).
2. **Evaluaciones y observabilidad de agentes:**
   - Conectar explícitamente el control de ciclos en *loop engineering*, la monitorización de pipelines en Python y las pruebas de calidad de datos en Dataform con el diseño de evaluaciones deterministas/LLM-as-a-judge y trazas de entrada/salida/herramientas para auditar cada paso del agente.
