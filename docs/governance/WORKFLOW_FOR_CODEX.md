# Guía breve de trabajo con Codex

Esta guía sirve para que cualquier colaborador continúe Goldcraft con las mismas reglas y sin reinventar herramientas que ya existen.

## Antes de cambiar algo

1. Leer el `AGENTS.md` de la raíz y el [Metamarco canónico](METAMARCO_CANONICO.md). No editar el Metamarco salvo que el propietario lo pida expresamente.
2. Leer [README](../../README.md) para entender Goldcraft, y después el [brief](../PRODUCT_BRIEF.md), el [roadmap](../backlog/ROADMAP.md), el ADR relevante y los documentos del área tocada.
3. Identificar qué es una decisión aprobada, qué es una propuesta y qué está pendiente de validar. Consultar fuentes oficiales actuales cuando la versión, seguridad o costo pueda haber cambiado.
4. Inspeccionar el estado Git y los archivos existentes antes de editar. Mantener los cambios pequeños y coherentes con la fase actual.

## Cómo resolver una necesidad

- Buscar primero una herramienta mantenida que cubra la necesidad; revisar funciones, licencia, versión, costo y solapamientos.
- Añadir código propio como último recurso, solo si hay una brecha concreta que las herramientas existentes no cubran. RPGCore coordina APIs y eventos: no vuelve a implementar economía, misiones, permisos o progresión.
- Para el servidor, usar Docker Compose y la imagen fijada por digest; ejecutar sin root, conservar datos en volumen persistente, fijar y verificar hashes de JARs, y no guardar binarios o secretos en Git.
- Adoptar de StockPilot Compose, CI, análisis con Trivy, revisión de seguridad y documentación que se mantiene junto al cambio. No copiar piezas de su stack de backend que Goldcraft no necesita (por ejemplo, PostgreSQL, Testcontainers, OpenAPI o una cuota universal de cobertura).
- No crear recursos OCI hasta que la tenancy confirme región de inicio, elegibilidad, cuota restante, capacidad y costo total USD 0. Si no se verifica todo, documentar el bloqueo y seguir con trabajo local independiente.
- Probar RPGSkills y Citizens/BetonQuest por separado. No dar compatibilidad por confirmada solo porque el proveedor publique una versión; registrar versión exacta, entorno, logs, resultado y límites.

## Cambios de producto y documentación

- No cambiar el brief canónico por inferencia. Resolver conflictos en ADR o registro de decisiones y pedir aclaración solo cuando una elección del propietario sea indispensable.
- Cada historia planificada mantiene actor, resultado, aceptación, dependencias, riesgos, prioridad MoSCoW y dos escenarios Gherkin (camino feliz y excepción/borde), además de DoR/DoD.
- Si cambia arquitectura o una premisa con impacto duradero, crear ADR numerado con contexto, decisión, consecuencias y fuentes. Mantener sincronizados roadmap, README, índice, riesgos y runbook donde corresponda.
- Separar hechos verificados, reglas de terceros, decisiones del propietario, hipótesis y resultados de pruebas. No presentar metas de concurrencia como capacidad garantizada.
- Para accesos y pruebas del staging, usar solo datos sintéticos. AuthMe con `online-mode=false` se queda en staging privado y conserva explícito el riesgo de suplantación y el conflicto con las reglas de Minecraft.

## Cierre de una tarea

1. Validar lo que pide el plan de trabajo y decir qué comandos/recorridos se ejecutaron y qué no se pudo probar.
2. Revisar diff, enlaces, secretos, hashes y consistencia documental.
3. Resumir archivos cambiados, razones, resultados y bloqueos. El propietario autorizó commits y push a `main`; esa autorización no permite crear infraestructura con costo o sin la verificación Always Free.
