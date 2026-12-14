# Documentación

## Estado de la fundación
- [Auditoría de cierre de fase 0](FOUNDATION_AUDIT.md): inventario, Git, vacíos y riesgos iniciales.
- Fases 0–2 están cerradas en alcance aprobado. El diseño documental de fase 3 quedó preparado el 2026-12-13; sus propuestas y puertas pendientes están en el [roadmap](backlog/ROADMAP.md). Fase 4 aún no inicia: no hay infraestructura, instalación, prueba Java/Bedrock ni restauración ensayada.

## Fuentes
- [Brief maestro](PRODUCT_BRIEF.md): visión y requisitos de producto. Planificación estratégica, versión 0.6; línea base Java/Paper 26.3.
- Metamarco normativo: `../../docs/METAMARCO_TRABAJO_PROJECT_LEADER.md`, fuera del repositorio y de solo lectura.

## Producto y descubrimiento
- [Dominio y alcance del MVP](product/DOMAIN_AND_MVP.md): actores, glosario, alcance aprobado y contextos candidatos.
- [Métricas de éxito](product/MVP_SUCCESS_METRICS.md): definiciones y umbrales aprobados para evaluación beta; no son benchmarks ni garantías de capacidad.
- [Monetización y programa de creadores](product/MONETIZATION_AND_CREATOR_PROGRAM.md): rangos, cosméticos, pase de temporada, roles y colaboraciones; propuesta con precios, mecanismos y tienda pendientes.

## Arquitectura
- [SAD inicial](architecture/SAD.md): límites y C4 propuestos, todavía sin contratos técnicos validados.
- [Matriz histórica de compatibilidad 26.1.2](architecture/PLUGIN_COMPATIBILITY_2026-12-13.md): versiones, soporte declarado, licencias, costos y límites consultados al definir esa baseline; consultar el stack esencial para la selección vigente.
- [Revisión de plugins del servidor de referencia](architecture/FRIEND_SERVER_PLUGIN_REVIEW_2026-12-14.md): comparación del inventario de la captura, cruces funcionales, compatibilidad declarada y recomendaciones; sin inspección de binarios/log real.
- [Stack esencial 26.3](architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md): conjunto mínimo propuesto, candidatura preferida de RPGSkills, solapamientos y bloqueos de compatibilidad/licencia.

## Seguridad y privacidad
- [Modelo de amenazas](security/THREAT_MODEL.md): riesgos cualitativos y controles propuestos, no implantados.
- [Opciones de acceso y autenticación](security/PLAYER_AUTHENTICATION_OPTIONS.md): diferencia entre Java oficial, Bedrock/Floodgate y `/register`; compatibilidad y conflicto de admitir clientes sin licencia oficial.
- [Datos y privacidad](security/DATA_AND_PRIVACY.md): inventario preliminar, retención pendiente y revisión de marco legal chileno.
- [Riesgos y supuestos](security/RISKS_AND_ASSUMPTIONS.md): registro vivo de incertidumbres y tratamiento.

## Operación
- [Preparación operativa](ops/OPERATIONS_READINESS.md): roles, acceso, red, secretos, monitoreo, backups e incidentes propuestos.
- [Plan de staging OCI](ops/OCI_STAGING_PLAN.md): escenarios de costos, límites y puertas de fase 4; no autoriza gasto ni despliegue.

## Gobernanza y backlog
- [Registro de decisiones y pendientes](adr/DECISIONS.md).
- [Backlog MVP](backlog/MVP.md): historias Gherkin y prioridades MoSCoW aprobadas para planificación.
- [Roadmap de ingeniería](backlog/ROADMAP.md).
- [Riesgos y supuestos](security/RISKS_AND_ASSUMPTIONS.md).

Los ADR individuales registran decisiones sustentadas; las propuestas pendientes se mantienen identificadas como tales en el registro, sin convertirlas en decisiones aceptadas.
