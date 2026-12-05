# Guía de Postulación y Respuestas Listas — Galadrim (`Software Engineer – Pool Freelance`)

- **URL principal de la oferta:** https://jobsforukrainefrance.welcomekit.co/companies/galadrim/jobs/software-engineer-freelance-madrid_madrid
- **Portal directo WelcomeKit Galadrim:** https://galadrim.welcomekit.co/jobs/software-engineer-freelance-madrid_madrid
- **URL canónica Welcome to the Jungle (ES):** https://www.welcometothejungle.com/es/companies/galadrim/jobs/software-engineer-freelance-madrid_madrid
- **Referencia oficial ATS (`wkit`):** `GALAD_QLr7Pq` *(organización `4JgaPa8`)*
- **Configuración real verificada del formulario:**
  - **`CV / Resume` (`mandatory`):** Adjuntar `Diego_de_la_Fuente_Alonso_CV_Galadrim_Software_Engineer_Freelance.pdf` *(alternativa editable `.docx` en esta misma carpeta)*.
  - `Cover Letter`, `Portfolio`, `LinkedIn`, `GitHub` y resto de campos multimedia figuran como `disabled` en la API actual de WelcomeKit (`GALAD_QLr7Pq`). Se incluye `Diego_de_la_Fuente_Alonso_Carta_Presentacion_Galadrim_Freelance.pdf` y un texto breve opcional por si el modal muestra casilla de comentario o te la solicitan por correo.

---

## 1. Datos Personales del Formulario Modal (`WelcomeKit`)

| Campo | Valor exacto a introducir |
| :--- | :--- |
| **Nombre (`First name`)** | `Diego` |
| **Apellidos (`Last name`)** | `de la Fuente Alonso` |
| **Email** | `diegodelafuentealonso@gmail.com` |
| **Teléfono** | `+34 626 68 71 79` |
| **Subtítulo / Titular (si lo pide)** | `Software & AI Engineer | Python · Go · Java / Web · SQL · Agentes IA (Claude & MCP)` |
| **CV / Resume (`*Obligatorio`)** | `Diego_de_la_Fuente_Alonso_CV_Galadrim_Software_Engineer_Freelance.pdf` |

---

## 2. Respuestas Exactas *Copy-Paste* a las 6 Preguntas Obligatorias (`ats_questions`)

### 1. La tarifa diaria propuesta es de 210€ sin IVA, ¿te parece bien? `*Obligatorio`
```text
Sí, la tarifa base propuesta de 210 € diarios (sin IVA) me parece adecuada para incorporarme al pool de freelances de Galadrim e iniciar primeras misiones, con total disposición para revisarla en el futuro según la complejidad y el alcance de los proyectos.
```

### 2. ¿Cuándo estás disponible para empezar? `*Obligatorio`
```text
Disponible para iniciar misión tras un preaviso estándar de 15 días naturales desde la confirmación, con disponibilidad inmediata esta misma semana para realizar el quiz técnico online de 15 minutos y las entrevistas por videollamada.
```

### 3. ¿Con qué frecuencia estás disponible? (¿?/5 días) `*Obligatorio`
*(Elige exactamente la opción que corresponda a tu situación contractual actual antes de enviar):*

- **Opción A — Dedicación completa estándar de las misiones (`5/5 días`, recomendada si vas a dedicarte en exclusiva al pool):**
```text
5/5 días a jornada completa (40 horas semanales), alineado con la duración media de misiones de 4 meses que indicáis, con flexibilidad para arrancar de forma progresiva si algún proyecto requiere fase previa de onboarding.
```

- **Opción B — Arranque parcial compatible mientras realizas la transición (`2–3/5 días` escalable a `5/5`):**
```text
Actualmente 2–3/5 días por semana en transición, ampliable a 5/5 días a jornada completa tras un preaviso estándar de 15 días naturales en cuanto se confirme la primera misión.
```

### 4. ¿Hablas español de forma profesional? `*Obligatorio`
```text
Sí, español nativo (Castilla y León), con comunicación técnica y de negocio clara tanto por escrito como en trato directo con clientes, Product Managers y equipos de ingeniería.
```

### 5. ¿Tienes actualmente autorización legal para trabajar en España? `*Obligatorio`
```text
Sí, cuento con autorización legal plena y vigente para residir, trabajar y facturar en España sin necesidad de visado ni patrocinio.
```

### 6. ¿Vives o vivirás en Madrid para cuando sea requerido? `*Obligatorio`
```text
Resido en Valladolid, con disponibilidad 100 % Full Remote desde España y conexión directa en AVE (~1 hora) para acudir presencialmente a vuestra oficina de Madrid o a reuniones con clientes siempre que una misión lo requiera.
```

---

## 3. Mensaje Breve Opcional *(si el modal muestra caja de presentación o comentario)*

```text
Hola equipo de Galadrim, os presento mi candidatura al pool freelance de Software Engineer. Supero la experiencia mínima solicitada tras trabajar en cuatro entornos reales (HORSE Technologies, FDS en DXC Technology, Ayuntamiento de Roperuelos del Páramo y Craftelier) combinando Python, Go, Spring Boot (Java), .NET/C#, Kotlin, SQL avanzado (BigQuery, Dataform, SQL Server) y desarrollo diario asistido por modelos Claude, Gemini y OpenAI (agent harnesses, loop engineering y MCP) con control estricto del codebase. Cuento con doble titulación DAW + DAM y Especialización en IA y Big Data, y quedo disponible para realizar el quiz online de 15 minutos.
```

---

## 4. Guía Táctica para las 3 Fases de Selección y Checklist Autónomo

1. **Antes de abrir el Quiz técnico online (15 minutos cronometrados):**
   - La oferta marca **React como requisito imprescindible** y enumera **TypeScript/JS, Node.js y PostgreSQL**. Dado que tu historial profesional en `perfil/master_cv.md` se centra en Python, Go, Spring Boot, .NET/C#, Kotlin y BigQuery/SQL Server, conviene repasar 45–60 minutos *antes* de pulsar iniciar en el quiz:
     - **React:** ciclo de renderizado de componentes funcionales, `useState`, `useEffect` (dependencias y *cleanup*), `useMemo`/`useCallback`, `keys` en listas y levantamiento de estado.
     - **TypeScript / JavaScript:** *event loop* (microtasks vs. macrotasks, `Promise.all`), `map`/`filter`/`reduce`, clausuras (*closures*), diferencias `interface` vs. `type`, genéricos básicos y *narrowing*.
     - **SQL / PostgreSQL:** `JOIN`s, `GROUP BY` + `HAVING`, índices B-tree, funciones ventana (`ROW_NUMBER()`, `RANK()`) y transacciones ACID.
2. **Videollamada 1 (30 min con Product Engineer) y Videollamada 2 (45 min con CTO + RR. HH.):**
   - Lleva preparado un guion de 5 minutos en español y otro equivalente en **inglés claro y estructurado (nivel B1)** explicando: (a) cómo diseñas utilidades en Python/Go y servicios REST seguros; (b) cómo trabajas con **Claude y MCP** manteniendo control humano sobre arquitectura, validaciones y calidad del código; y (c) tu experiencia traduciendo reglas de negocio complejas entre entornos (`DEV -> QAS -> PRD`).
3. **Checklist legal/fiscal antes de facturar la primera misión (`remote-international-jobs`):**
   - [ ] Revisar compatibilidad y ausencia de cláusula de exclusividad respecto a **HORSE Technologies**.
   - [ ] Consultar con gestoría alta en **RETA (autónomos)**, **IAE**, **IRPF** e **IVA** (21 % si factura a filial española de Galadrim; o alta previa en **ROI / VIES** con inversión del sujeto pasivo si la contratación mercantil es directa con la matriz francesa).
   - [ ] **Control humano:** Verifica cada campo y elige entre Opción A o B de la pregunta 3 antes de pulsar enviar en el formulario de WelcomeKit.
