# Guía de Postulación y Respuestas Listas — Meridial / Invisible Technologies (`Coding Specialist – Español de España`)

- **URL de la oferta:** https://job-boards.greenhouse.io/agency/jobs/4606950101
- **URL directa del formulario Greenhouse:** https://job-boards.greenhouse.io/agency/jobs/4606950101#app
- **Archivos listos en esta carpeta:**
  - **Resume/CV (`*Obligatorio` en Greenhouse):** `Diego_de_la_Fuente_Alonso_CV_Meridial_Coding_Specialist.pdf` *(alternativa Word ATS: `Diego_de_la_Fuente_Alonso_CV_Meridial_Coding_Specialist.docx`)*
  - **Cover Letter *(Opcional / para fases posteriores en el portal de Invisible)*:** `Diego_de_la_Fuente_Alonso_Cover_Letter_Meridial.pdf` *(este formulario de Greenhouse no muestra casilla de Cover Letter; guárdala por si te la piden durante el onboarding)*

---

## 1. Respuestas Exactas Campo por Campo para el Formulario Oficial (`Greenhouse`)

*(Valores verificados directamente contra el esquema real del formulario `4606950101` en la API de Greenhouse).*

| Nº | Campo en el formulario de Meridial (`Greenhouse`) | Carácter | Respuesta exacta a introducir / seleccionar |
| :-: | :--- | :---: | :--- |
| **1** | **First Name** | `*Obligatorio` | `Diego` |
| **2** | **Last Name** | `*Obligatorio` | `de la Fuente Alonso` |
| **3** | **Email** | `*Obligatorio` | `diegodelafuentealonso@gmail.com` |
| **4** | **Phone** | `*Obligatorio` | `+34 626 68 71 79` |
| **5** | **Resume/CV** | `*Obligatorio` | Subir **`Diego_de_la_Fuente_Alonso_CV_Meridial_Coding_Specialist.pdf`** *(si usas `Enter manually`, pega texto plano en inglés del mismo CV)* |
| **6** | **What country are you currently a resident of?** | `*Obligatorio` | Seleccionar **`Spain`** |
| **7** | **If you are currently based in United States, please confirm your current state of residence...** | `*Obligatorio` | Seleccionar **`I am not located in the USA currently`** *(OJO: aunque el enunciado dice `"I am not located in the United States"`, la opción literal existente en el desplegable de Greenhouse es **`I am not located in the USA currently`**)* |
| **8** | **LinkedIn Profile** | `*Obligatorio` | Pegar la URL completa de tu perfil real de LinkedIn (`https://www.linkedin.com/in/...`) — *(no consta en `master_cv.md`, verifica tu URL exacta antes de enviar)* |
| **9** | **Please acknowledge that you have read and agree to our Privacy Policy.** | `*Obligatorio` | Marcar **`Yes`** *(previa lectura de https://www.invisible.co/privacy-policy)* |

> **Recordatorio de control humano:** Revisa todos los campos, comprueba tu enlace real de LinkedIn y verifica el archivo adjunto antes de pulsar **`Submit Application`**.

---

## 2. Textos *Copy-Paste* para el Portal Posterior de Onboarding / Evaluación de Invisible Technologies

### A. Presentación breve en inglés (*si la plataforma pide un resumen o nota adicional*)
```text
I am a software, data, and AI developer based in Valladolid, Spain (native Castilian Spanish speaker) with hands-on experience in Python, Go, Java (Spring Boot), C# (.NET), Kotlin, RESTful APIs, and advanced SQL (Google BigQuery, Dataform, SQL Server). At HORSE Technologies, I build AI agent harnesses, loop engineering workflows, RAG pipelines, and Model Context Protocol (MCP) integrations across Gemini, Claude, and OpenAI, routinely analyzing model reasoning failures and documenting reproducible error traces.
```

### B. Presentación breve en español de España (*si la prueba de idioma o perfil pide bio en castellano*)
```text
Soy desarrollador de software e ingeniero de datos e IA residente en Valladolid (español nativo de España). Cuento con experiencia práctica en Python, Go, Java (Spring Boot), C# (.NET), Kotlin, diseño y aseguramiento de APIs REST y optimización SQL en Google BigQuery, Dataform y SQL Server. En HORSE Technologies diseño sistemas con agentes de IA (agent harnesses, loop engineering, RAG e integraciones MCP con Gemini, Claude y OpenAI), lo que me permite auditar fallos lógicos de modelos de lenguaje y documentar trazas reproducibles y soluciones paso a paso con claridad técnica en español peninsular.
```

### C. Tarifa orientativa si preguntan expectativa (*Hourly Rate — Contractor*)
- **Rango publicado por Meridial:** `$8 – $65 USD/hour`
- **Respuesta recomendada si piden cifra abierta en el portal:** **`$28 – $38 USD/hour (flexible depending on project scope and technical assessment)`** *(calibrado para España en contrato freelance por horas teniendo en cuenta costes de autónomo/RETA y ausencia de vacaciones pagadas)*.

---

## 3. Guía Táctica para la Evaluación Práctica de Meridial (Metacognición y Español de España)

La oferta recalca dos criterios clave: **"showing your work"** (comunicación metacognitiva paso a paso) y **naturalidad y corrección del español de España**:

1. **Estructura recomendada al auditar o depurar código generado por un LLM:**
   - **Diagnóstico directo:** Indica qué falla exactamente y en qué línea o condición límite se produce el error.
   - **Traza reproducible:** Muestra una entrada mínima concreta (*input*) que dispare el fallo, el resultado erróneo obtenido y el resultado esperado.
   - **Causa raíz técnica:** Explica el motivo subyacente (p. ej., condición de carrera en flujo asíncrono, mutación compartida de estado, consulta SQL no indexada/sin particionar, validación ausente en endpoint REST o manejo incorrecto de excepciones).
   - **Corrección y justificación:** Aporta el código corregido, compara complejidad temporal/espacial si aplica y verifica casos borde (*edge cases*).
2. **Cuidado lingüístico (Español de España vs. calcos literales):**
   - Mantén un registro natural de ingeniería en España: alterna términos asentados en el sector (*endpoint*, *payload*, *bug*, *parsear*, *framework*) con castellano técnico preciso (*gestión de excepciones*, *condición de carrera*, *traza de error reproducible*, *bucle*, *inyección de dependencias*, *despliegue*), evitando traducciones robóticas palabra por palabra del inglés (*"hacer sentido"* -> *"tener sentido"*, *"aplicar a"* -> *"presentarse / optar a"*, *"correr un script"* -> *"ejecutar un script"*).

---

## 4. Checklist Previo de *Contractor* en España (`remote-international-jobs`)

- [ ] **Compatibilidad contractual:** Confirmar que tu contrato actual en HORSE Technologies no incluye pacto de exclusividad ni conflicto de intereses con colaboraciones freelance asíncronas fuera de horario laboral.
- [ ] **Situación fiscal y Seguridad Social:** Consultar con gestoría antes de facturar el encuadre en RETA / pluriactividad y la emisión de facturas a cliente extranjero fuera de la UE (reglas de localización del IVA y retenciones/IRPF).
- [ ] **Entorno técnico propio:** Equipo seguro, conexión de internet de alta velocidad y disponibilidad asíncrona en huso horario `CET/UTC+1`.
