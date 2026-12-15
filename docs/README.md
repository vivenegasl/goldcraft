# Documentación

## Estado de la fundación
- [Auditoría de cierre de fase 0](FOUNDATION_AUDIT.md): inventario, Git, vacíos y riesgos iniciales.
- Fases 0–3 están completas en su alcance acordado. En fase 4, Paper arrancó localmente en dos perfiles; RPGSkills quedó bloqueado por errores, Citizens + BetonQuest cargaron sin probar misiones, y Trivy detectó vulnerabilidades críticas que bloquean el despliegue. OCI sigue sin provisionar. Ver el [informe de pruebas locales](ops/LOCAL_STAGING_VALIDATION_2026-12-15.md), el [roadmap](backlog/ROADMAP.md) y el [plan de staging OCI](ops/OCI_STAGING_PLAN.md).

## Fuentes
- [Brief maestro](PRODUCT_BRIEF.md): visión y requisitos de producto. Planificación estratégica, versión 0.6; línea base Java/Paper 26.1.2; ver [ADR-006](adr/ADR-006-paper-26-1-2-plugin-compatibility.md).
- [Metamarco completo](governance/METAMARCO_CANONICO.md): reglas normativas versionadas para que todos los colaboradores las tengan al abrir el repositorio.
- [Guía de trabajo con Codex](governance/WORKFLOW_FOR_CODEX.md): orden de lectura, decisiones, pruebas y cierre de tareas.

## Producto y descubrimiento
- [Dominio y alcance del MVP](product/DOMAIN_AND_MVP.md): actores, glosario, alcance aprobado y contextos candidatos.
- [Métricas de éxito](product/MVP_SUCCESS_METRICS.md): definiciones y umbrales aprobados para evaluación beta; no son benchmarks ni garantías de capacidad.
- [Monetización y programa de creadores](product/MONETIZATION_AND_CREATOR_PROGRAM.md): rangos, cosméticos, pase de temporada, roles y colaboraciones; propuesta con precios, mecanismos y tienda pendientes.

## Arquitectura
- [SAD inicial](architecture/SAD.md): límites y C4 propuestos, todavía sin contratos técnicos validados.
- [Matriz histórica de compatibilidad 26.1.2](architecture/PLUGIN_COMPATIBILITY_2026-12-13.md): investigación inicial del 2026-12-13. Las versiones exactas de staging vigentes están en el stack y manifiesto actuales.
- [Revisión de plugins del servidor de referencia](architecture/FRIEND_SERVER_PLUGIN_REVIEW_2026-12-14.md): comparación del inventario de la captura, cruces funcionales, compatibilidad declarada y recomendaciones; sin inspección de binarios/log real.
- [Stack esencial 26.1.2](architecture/ESSENTIAL_PLUGIN_STACK_2026-12-15.md): candidatos fijados y resultados de arranque; no equivale a compatibilidad de juego. El stack 26.3 anterior se conserva como histórico.
- [Informe de pruebas locales 2026-12-15](ops/LOCAL_STAGING_VALIDATION_2026-12-15.md): versiones, resultado de arranque, errores de plugins y compuerta Trivy. No incluye pruebas con clientes ni OCI.
- [Manifiesto de staging](../deploy/oci/staging/plugins.manifest.json): URLs, versiones, hashes, licencias y estado de compatibilidad de Paper y plugins fijados.
- [Compose de staging](../deploy/oci/staging/compose.yaml): dos perfiles aislados para evaluar RPGSkills y Citizens + BetonQuest.

## Seguridad y privacidad
- [Modelo de amenazas](security/THREAT_MODEL.md): riesgos cualitativos y controles propuestos, no implantados.
- [Opciones de acceso y autenticación](security/PLAYER_AUTHENTICATION_OPTIONS.md): diferencia entre Java oficial, Bedrock/Floodgate y `/register`; compatibilidad y conflicto de admitir clientes sin licencia oficial.
- [Datos y privacidad](security/DATA_AND_PRIVACY.md): inventario preliminar, retención pendiente y revisión de marco legal chileno.
- [Riesgos y supuestos](security/RISKS_AND_ASSUMPTIONS.md): registro vivo de incertidumbres y tratamiento.

## Operación
- [Preparación operativa](ops/OPERATIONS_READINESS.md): roles, acceso, red, secretos, monitoreo, backups e incidentes propuestos.
- [Plan de staging OCI](ops/OCI_STAGING_PLAN.md): precomprobación Always Free, despliegue en Docker Compose, red, operación, copias y validaciones. La VM no se crea hasta verificar USD 0 y capacidad.

## Gobernanza y backlog
- [Registro de decisiones y pendientes](adr/DECISIONS.md).
- [Backlog MVP](backlog/MVP.md): historias Gherkin y prioridades MoSCoW aprobadas para planificación.
- [Roadmap de ingeniería](backlog/ROADMAP.md).
- [Riesgos y supuestos](security/RISKS_AND_ASSUMPTIONS.md).

Los ADR individuales registran decisiones sustentadas; las propuestas pendientes se mantienen identificadas como tales en el registro, sin convertirlas en decisiones aceptadas.
