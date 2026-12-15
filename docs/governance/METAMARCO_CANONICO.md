# 🏛️ Metamarco Canónico de Ingeniería y Liderazgo de Proyectos TI (SSOT)
### Single Source of Truth (Fuente Única de Verdad) para Arquitectura, Gobernanza Ágil y Entrega de Software

> **Líder Técnico & Arquitecto:** Víctor Venegas Lindzay  
> **Estado:** Documento Normativo Inviolable (Doc-as-Code)  
> **Ámbito de Aplicación:** Todos los proyectos de software, consultoría tecnológica, iniciativas de portafolio y pilotos empresariales (ValVic, StockPilot, Styropek, etc.).  
> **Fundamentos Teóricos & Estándares:** DDD (Domain-Driven Design), 12-Factor App, ITIL v4, Lean Thinking, Scrum (SPOPC/SMPC/SDPC), Ciberseguridad Defensiva (NIST/OWASP/LCSPC), Gobernanza de IA (AIRMPC™) y DevOps (DORA Metrics).

---

## 🧭 Preámbulo: Filosofía Operacional y Principios Rectores

1. **Doc-as-Code:** Toda decisión, contrato, arquitectura y requerimiento vive en el repositorio como código versionado (Markdown, YAML, OpenAPI, PlantUML/Mermaid). No existen especificaciones verbales ni acuerdos no documentados.
2. **Problem-First antes de Technology-First:** Jamás se escribe código sin un dolor de negocio cuantificado y validado por los usuarios.
3. **No Reinventar la Rueda:** Si la industria ya resolvió un problema estándar (motores transaccionales ACID, serializadores, capas de autenticación, colas de mensajería, bibliotecas de validación), se adoptan soluciones maduras del estado del arte. El esfuerzo de ingeniería se concentra exclusivamente en la lógica de dominio y los diferenciales del negocio.
4. **Cultura Blameless & Post-Mortem Radical:** Los errores operacionales y fallos de software no se ocultan ni se castigan individualmente; se auditan mediante análisis de causa raíz (*5 Whys*), se corrigen en la arquitectura y se congelan como **ADRs (Architectural Decision Records)** para blindar al sistema de por vida.

---

```mermaid
flowchart LR
    E1["1. Descubrimiento & Dominio<br/>(DDD, Lean, AS-IS / TO-BE)"]
    E2["2. Contratos & Arquitectura<br/>(SAD C4, ERD, OpenAPI, Gherkin x2)"]
    E3["3. Seguridad & Privacidad<br/>(Zero-Trust, RBAC, Ley 19.628, Ledger)"]
    E4["4. IA Responsable & Gobernanza<br/>(AIRMPC, Human-in-the-Loop, Zero-Data)"]
    E5["5. Calidad, Delivery & DevOps<br/>(DORA, Cobertura >85%, 12-Factor)"]
    E6["6. Continuidad, ITIL & Cultura<br/>(SLAs, Blameless Post-Mortem, ADRs)"]

    E1 --> E2 --> E3 --> E4 --> E5 --> E6
```

---

## 📌 Etapa 1: Descubrimiento de Negocio y Modelado de Dominio (Business Discovery & DDD)

* **Propósito:** Comprender la raíz del dolor empresarial, erradicar la ambigüedad conceptual y delimitar con precisión matemática el impacto operativo.
* **Disciplina de Referencia:** Scrum Product Owner (SPOPC®), Lean Thinking y Domain-Driven Design (Eric Evans).

### Artefactos y Reglas de la Etapa:
1. **Lenguaje Ubicuo (Ubiquitous Language):**  
   Construcción de un glosario de dominio compartido entre negocio e ingeniería. Si el negocio habla de *"Lote de Perla EPS"*, *"Desviación de Pentano"* o *"Reserva en Vuelo"*, el código y la base de datos deben utilizar exactamente esos términos, prohibiendo traducciones arbitrarias.
2. **Delimitación de Contextos Acotados (Bounded Contexts):**  
   Mapear qué subsistemas existen (ej. *Laboratorio*, *Producción*, *Despacho*) y definir los contratos de integración (Context Mapping: Shared Kernel, Customer/Supplier o Anti-Corruption Layer - ACL).
3. **Mapeo Lean AS-IS vs. TO-BE:**
   - **Flujo AS-IS (Actual):** Identificación explícita de los 3 desperdicios Lean:
     - *Muda (Desperdicio):* Tareas manuales repetitivas, doble digitación de planillas, esperas telefónicas.
     - *Muri (Sobrecarga):* Estrés y horas extras de operarios o analistas en cierres de mes o auditorías.
     - *Mura (Variabilidad):* Dispersión de criterios entre turnos o falta de estandarización.
   - **Cálculo de Tiempos:** Medición de *Lead Time* (tiempo total desde solicitud hasta entrega) versus *Cycle Time* (tiempo efectivo de procesamiento de valor).
   - **Flujo TO-BE (Futuro):** Diseño del proceso optimizado, eliminando cuellos de botella mediante automatización y reglas de negocio deterministas.

---

## 📐 Etapa 2: Contratos, Arquitectura y Especificación Formal (Doc-as-Code & Specification)

* **Propósito:** Formalizar la arquitectura del sistema antes de escribir código, estableciendo contratos inmutables entre clientes, servicios y almacenamiento.
* **Disciplina de Referencia:** Scrum Developer (SDPC™), Principios 12-Factor App y Arquitectura de Software canónica.

### Artefactos y Reglas de la Etapa:
1. **SAD (Software Architecture Document) Completo:**
   - **Modelo C4:**
     - *Nivel 1 (Contexto del Sistema):* Usuarios, sistemas externos (SAP, proveedores) y fronteras perimetrales.
     - *Nivel 2 (Contenedores):* Aplicaciones web, APIs backend, bases de datos y colas de eventos.
     - *Nivel 3 (Componentes):* Controladores, servicios de dominio, repositorios y adaptadores de infraestructura.
   - **Diagrama de Entidad-Relación (ERD) Formal:** Esquema de base de datos relacional con normalización estricta, claves primarias, claves foráneas, índices de alto rendimiento y restricciones `CHECK`.
2. **Contratos de Interfaz (OpenAPI / AsyncAPI):**  
   Toda API REST debe contar con su especificación OpenAPI 3.1 tipada antes de que el frontend o servicios consumidores comiencen su desarrollo.
3. **Product Backlog en Gherkin (Regla Inviolable de 2 Escenarios):**  
   Cada Historia de Usuario (US) debe contar con una **Definition of Ready (DoR)** estricta y **al menos dos escenarios Gherkin formales**:
   - **Escenario 1 (Camino Feliz / Happy Path):** El flujo óptimo estándar de negocio.
   - **Escenario 2 (Caso de Borde / Excepción / Falla de Control):** Manejo de datos fuera de rango, duplicidad, caída de servicio externo o conflicto de concurrencia.
   ```gherkin
   # Ejemplo Canónico Obligatorio
   Funcionalidad: Validación de Especificación Técnica de Parámetro

     Escenario: Registro exitoso dentro de especificación (Camino Feliz)
       Dado que el analista ingresa un valor de pentano de 5.4% para el lote "L-2026-01"
       Y la tolerancia establecida es entre 5.0% y 6.0%
       Cuando el sistema procesa el registro analítico
       Entonces el estado del ensayo se marca como "CONFORME"
       Y el lote avanza a estado "APTO_PARA_ACONDICIONAMIENTO"

     Escenario: Detección y bloqueo automático por desviación (Caso Borde)
       Dado que el analista ingresa un valor de pentano de 6.3% para el lote "L-2026-01"
       Cuando el sistema detecta que el valor supera el límite superior de 6.0%
       Entonces el estado del ensayo se marca como "NO_CONFORME"
       Y el lote queda automáticamente en estado "RETENIDO_POR_CALIDAD"
       Y se emite una alerta crítica inmediata al Jefe de Planta
       Y se exige la justificación obligatoria del supervisor para cualquier reapertura
   ```
4. **Priorización MoSCoW:** Delimitación quirúrgica de entregables (Must Have para el MVP, Should Have para el release, Could Have para el backlog futuro, Won't Have en esta fase).
5. **Registros de Decisiones de Arquitectura (ADRs):**  
   Cada tecnología, patrón o compensación arquitectónica se formaliza en un archivo markdown numerado bajo estructura Nygard: `Título`, `Estado`, `Contexto de Negocio`, `Decisión Tomada`, `Consecuencias Positivas` y `Consecuencias Negativas / Mitigaciones`.
6. **Cumplimiento 12-Factor App:** Configuración desacoplada en variables de entorno, procesos sin estado (*stateless*), paridad estricta entre entornos de desarrollo, pruebas y producción, y logs tratados como flujos de eventos.

---

## 🛡️ Etapa 3: Seguridad y Privacidad por Diseño (Security & Privacy by Design)

* **Propósito:** Blindar los activos corporativos, garantizar la confidencialidad industrial y cumplir normativas legales y de ciberseguridad desde el día cero.
* **Disciplina de Referencia:** Lead Cybersecurity Professional (LCSPC), CAPC, CSFPC y NIST Cybersecurity Framework.

### Directrices y Reglas de la Etapa:
1. **Gobernanza de Datos Personales e Industriales:**  
   Cumplimiento de la **Ley N° 19.628 de Protección de la Vida Privada (Chile)** y estándares internacionales (GDPR / ISO 27001). Los datos de usuarios y clientes deben ser disociados, anonimizados y contar con consentimiento explícito de tratamiento.
2. **Aislamiento Multi-Tenant & RBAC:**  
   - En arquitecturas multi-inquilino, toda consulta a la base de datos debe filtrar de forma inviolable por `tenant_id` a nivel ORM o esquema particionado.
   - Principio de menor privilegio con Control de Acceso Basado en Roles (RBAC: *Operador*, *Supervisor*, *Auditor*, *Administrador*).
3. **Cifrado Fuerte:**  
   Cifrado obligatorio de extremo a extremo: TLS 1.3 en tránsito y AES-256 en reposo para volúmenes de base de datos y respaldos.
4. **Audit Trail / Ledger Inmutable Contable:**  
   En sistemas de manufactura, calidad o finanzas, **los registros nunca se modifican ni se eliminan con `UPDATE` destructivo o `DELETE`**. Cada transacción genera un registro de auditoría append-only con timestamp UTC, usuario responsable, hash criptográfico e instantánea de los valores previos (garantía de no repudio ISO 9001).
5. **Política Estricta de Datos Sintéticos (Mock Data):**  
   Queda terminantemente prohibido utilizar bases de datos productivas reales, fórmulas químicas de planta o secretos industriales para pruebas, demos o prototipos. Todo el entorno de desarrollo opera con datos sintéticos generados algorítmicamente.

---

## 🤖 Etapa 4: Inteligencia Artificial Responsable y Gobernanza (AI Risk Management & Pragmatism)

* **Propósito:** Explotar las capacidades cognitivas de la IA generativa sin exponer datos confidenciales, evitar alucinaciones y mantener el control humano sobre decisiones críticas.
* **Disciplina de Referencia:** AI Risk Manager (AIRMPC™), Certified Artificial Intelligence Professional (CAIPC®) y Generative AI Professional (GAIPC™).

### Directrices y Reglas de la Etapa:
1. **Política Zero-Data (Zero Data Retention & Training):**  
   Ningún dato sensible, informe interno o parámetro confidencial puede ser enviado a modelos de IA públicos que utilicen los prompts para reentrenamiento. Solo se autorizan endpoints empresariales con cláusula explícita de *Zero Data Retention*.
2. **Prohibición de Prompts Abiertos No Controlados:**  
   La IA no interactúa con el usuario mediante cajas de texto caóticas en flujos transaccionales. Toda llamada a modelos de lenguaje debe emplear esquemas estructurados cerrados (**JSON Schema / Tool-Calling determinista**) con validación perimetral de tipos mediante Pydantic o Zod.
3. **Principio Human-in-the-Loop Obligatorio:**  
   La IA jamás emite juicios definitivos de calidad, liberación de productos, transferencias financieras ni diagnósticos legales de forma autónoma. Su rol es clasificar, resumir o resaltar anomalías; la aprobación final recae siempre en un profesional humano facultado.
4. **RAG Acotado a Fuentes Canónicas (Anti-Alucinación):**  
   Los sistemas de recuperación aumentual por generación (RAG) deben indexar exclusivamente manuales técnicos oficiales, normas ISO o políticas internas auditadas. La respuesta debe incluir citas textuales y números de página obligatorios.
5. **Circuit Breakers y Fallback Determinista:**  
   Si la API del modelo de lenguaje experimenta degradación de latencia o falla, el sistema debe activar un interruptor de circuito (*Circuit Breaker*) y conmutar a reglas lógicas deterministas sin interrumpir la operación del usuario.

---

## ⚙️ Etapa 5: Calidad, Delivery e Integración Continua (DevOps, Testing & DORA)

* **Propósito:** Garantizar que el software sea robusto, predecible y desplegable en cualquier momento con cero fricción y alta frecuencia.
* **Disciplina de Referencia:** DevOps Advanced (DAPC/DFPC/DEPC) y Calidad de Software formal.

### Directrices y Reglas de la Etapa:
1. **Pirámide de Pruebas Automatizadas (>85% Cobertura):**
   - *Pruebas Unitarias:* Verificación matemática de funciones de cálculo, validaciones de dominio y transiciones de estado.
   - *Pruebas de Integración con Infraestructura Real:* Uso obligatorio de contenedores efímeros (Testcontainers) para PostgreSQL/Oracle, evitando pruebas sobre bases de datos simuladas en memoria que no replican bloqueos de concurrencia.
   - *Pruebas de Concurrencia de Estrés (Patrón StockPilot):* Validación con pools de hilos concurrentes compitiendo en el mismo milisegundo para verificar que bloqueos pesimistas (`SELECT ... FOR UPDATE`), serialización y transacciones ACID impidan condiciones de carrera y sobreventa.
2. **Métricas DORA (DevOps Research and Assessment):**
   - *Deployment Frequency (DF):* Despliegues frecuentes y de bajo riesgo mediante pipelines automatizados.
   - *Lead Time for Changes (LTTC):* Tiempo mínimo desde que un commit pasa las pruebas hasta que está en staging/producción.
   - *Change Failure Rate (CFR):* Tasa de fallo en producción menor al 5%.
   - *Failed Deployment Recovery Time (MTTR):* Capacidad de rollback instantáneo ante incidencias.
3. **Hardening de Contenedores y Seguridad en Pipeline:**
   - Dockerfiles multi-stage (separación estricta de compilador vs runtime mínimo).
   - Ejecución bajo usuarios sin privilegios de root (`USER 1001` o `non-root`).
   - Escaneo automático de vulnerabilidades (CVEs) con Trivy o SonarQube en el pipeline de CI/CD antes de autorizar el build.
4. **Definition of Done (DoD) Inviolable:**  
   Ninguna tarea se considera terminada si no cuenta con: pruebas automatizadas pasando con >85% de cobertura, documentación OpenAPI actualizada, escaneo de seguridad sin vulnerabilidades críticas y revisión de pares aprobada.

---

## 🔄 Etapa 6: Continuidad Operacional, Gestión del Cambio y Cultura (ITIL v4 & Post-Mortem)

* **Propósito:** Asegurar la adopción real del software en el terreno humano, gobernar los niveles de servicio y aprender sistemáticamente de los fallos operacionales.
* **Disciplina de Referencia:** ITIL v4 Foundation y Scrum Master (SMPC®).

### Directrices y Reglas de la Etapa:
1. **Gestión del Cambio Organizacional (SMPC):**
   - El mayor riesgo de un proyecto de software en plantas industriales no es el código, sino la resistencia humana al cambio (miedo a perder el control del Excel o sentirse vigilado).
   - Estrategia de adopción gradual: identificación de líderes de opinión internos (*Champions*), sesiones cortas de capacitación práctica y diseño de interfaces con baja carga cognitiva.
2. **Definición de Acuerdos de Nivel de Servicio (SLAs / SLOs):**  
   Establecimiento de tiempos de respuesta y resolución ante incidentes:
   - *Severidad 1 (Bloqueo Total de Planta):* Respuesta < 15 min, resolución o rollback < 2 horas.
   - *Severidad 2 (Degradación de Módulo):* Respuesta < 1 hora, resolución < 8 horas.
   - *Severidad 3 (Mejora Menor):* Priorizado en el siguiente Sprint Planning.
3. **Cultura Blameless & Protocolo Post-Mortem Radical:**
   - Ante cualquier falla en producción o incidente de seguridad, se convoca una reunión de análisis sin culpables (*Blameless Post-Mortem*).
   - Se redacta un informe formal estructurado:
     1. *Línea de tiempo del incidente (minuto a minuto).*
     2. *Análisis de los 5 Porqués (5 Whys) para hallar la causa raíz sistémica.*
     3. *Acciones correctivas inmediatas y preventivas a largo plazo.*
     4. **Congelamiento en ADR:** La lección aprendida se convierte obligatoriamente en un nuevo **Architectural Decision Record** en el repositorio.
4. **Observabilidad y Telemetría:**  
   Implementación de logs estructurados en JSON, correlación de solicitudes mediante `trace_id` e instrumentalización de métricas de salud (latencia de base de datos, uso de CPU, transacciones por segundo).

---

## 📋 Cuadro de Mando de Cumplimiento del Metamarco

| Etapa | Responsable / Rol | Pregunta de Control Inviolable | Evidencia Requerida en Repositorio |
| :--- | :--- | :--- | :--- |
| **1. Dominio** | SPOPC / Lead Analyst | ¿Entendemos el dolor y el lenguaje del cliente sin traducir arbitrariamente? | Glosario Ubicuo + Diagrama AS-IS / TO-BE en `docs/` |
| **2. Contratos** | SDPC / Architect | ¿Están los contratos, el SAD y los 2 escenarios Gherkin por US antes de programar? | `SAD.md`, ERD, OpenAPI spec, Backlog Gherkin |
| **3. Seguridad** | LCSPC / Security Lead | ¿Cumple con privacidad (Ley 19.628), RBAC y ledger inmutable sin datos reales? | ADR de Cifrado/Ledger, script de datos sintéticos |
| **4. IA** | AIRMPC / AI Specialist | ¿Hay Human-in-the-Loop, política Zero-Data y fallback determinista garantizado? | Matriz de Riesgo AI, JSON Schemas de Tool-Calling |
| **5. DevOps** | DAPC / QA Lead | ¿Pasan los tests concurrentes (>85% cov) en Docker no-root con métricas DORA? | Suite Testcontainers, Dockerfile multi-stage, CI logs |
| **6. Cultura** | SMPC / Service Lead | ¿Existen SLAs, manuales y el post-mortem congelado en ADR ante fallos? | Matriz de SLAs, Post-Mortems numerados en `docs/adr/` |

---
*Este documento es la norma suprema de ingeniería en todos los proyectos liderados por Víctor Venegas Lindzay. Cualquier excepción debe ser formalmente justificada y aprobada en un ADR.*
