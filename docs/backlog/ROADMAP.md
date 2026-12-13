# Roadmap de ingeniería

**Estado:** fase 0 cerrada; entregables de fase 1 preparados como propuestas para revisión. Sin fechas ni autorización de despliegue. La prioridad de historias y metas de éxito no se consideran aceptadas hasta aprobación del propietario.

## Fase 0 — Fundación documental (completada)
Fuentes canónicas, límites del repositorio, SAD inicial, registro de decisiones y riesgos publicados. Evidencia: [auditoría de fundación](../FOUNDATION_AUDIT.md).

## Fase 1 — Descubrimiento y alcance del MVP (propuesta preparada)
- **Must:** acordar actores, glosario ubicuo y límites candidatos de contexto.
- **Must:** conservar el alcance de lanzamiento del brief y priorizar historias con MoSCoW.
- **Must:** criterios de aceptación, dependencias, riesgos, DoR/DoD y dos o más escenarios Gherkin por historia (feliz y excepción/borde).
- **Must:** definir métricas de activación, retención, actividad, concurrencia, estabilidad y recorridos Java/Bedrock; umbrales presentados como candidatos pendientes de aprobación.
- **Salida:** revisión del propietario del [modelo de dominio](../product/DOMAIN_AND_MVP.md), [backlog MVP](MVP.md) y [métricas propuestas](../product/MVP_SUCCESS_METRICS.md). La aprobación de prioridades/umbrales cierra fase 1.

## Fase 2 — Verificación tecnológica y arquitectura
- Revisar fuentes oficiales de Paper, Java, Geyser/Floodgate, Nexo, Scaffolding y demás componentes candidatos; registrar fecha, compatibilidad declarada, licencias, dependencias y límites.
- Distinguir documentación del proveedor de pruebas propias; validar combinaciones exactas en un entorno aislado.
- Completar SAD/C4 y contratos entre RPGCore, plugins y persistencia; identificar el dueño de cada dato y comportamiento.
- Abrir ADRs numerados para decisiones con alternativas y consecuencias; no fijar versiones Minecraft/Paper/Java antes de verificarlas.
- **Salida:** arquitectura sustentada para prototipo, con incertidumbres visibles.

## Fase 3 — Seguridad y preparación operativa
- Modelar amenazas específicas del juego: suplantación Java/Bedrock, abuso de permisos, duplicación de objetos, fraude económico, exposición de datos y denegación de servicio.
- Definir mínimo privilegio, secretos, datos personales, auditoría económica/administrativa, límites de confianza y controles de plugins.
- Verificar cuotas, costos y región OCI; medir carga representativa antes de dimensionar. A1 2 OCPU/12 GB sigue siendo hipótesis.
- Definir backups, retención, recuperación, monitoreo, staging y rollback; no declarar continuidad verificada hasta ensayar restauración.
- **Salida:** revisión de amenazas y operación, sin infraestructura productiva desplegada.

## Fase 4 — Prototipo técnico y evidencia
- Validar conexión Java/Bedrock en clientes y controles objetivo, pipeline de recursos y flujos críticos del MVP.
- Medir rendimiento, concurrencia, estabilidad y latencia con carga acordada; registrar entorno y resultados.
- Automatizar CI para código/configuración propia, pruebas pertinentes y análisis de dependencias/secretos.
- **Salida:** evidencia que confirme o cambie decisiones de arquitectura y criterios de aceptación.

## Fase 5 — Implementación de MVP y beta
- Implementar el alcance aceptado con pruebas unitarias/de integración, pruebas reales Java/Bedrock y controles contra duplicación/fraude.
- Completar revisión de seguridad, observabilidad, soporte/moderación y restauración antes de beta cerrada.
- **Salida:** beta evaluable; lanzamiento condicionado a estabilidad, experiencia, moderación y métricas aprobadas.

## Fase 6 — Operación y expansión condicionada
- **Should:** decidir nuevas zonas, sistemas sociales y cosméticos con evidencia de retención, concurrencia, costos y capacidad operativa.
- **Could:** evaluar Velocity, procesos separados, mazmorras privadas y minijuegos completos solo ante necesidad demostrable.
- **Fuera del alcance de las fases 0–1:** despliegue OCI, instalación de plugins y código de servidor. Varias regiones, Velocity y minijuegos completos solo se consideran más adelante ante necesidad demostrable.

## Definition of Ready para historias
Problema/actor identificados; resultado observable; prioridad MoSCoW; dependencias/riesgos conocidos; criterios de aceptación y escenarios Gherkin felices y de excepción; datos/permisos implicados; plan de prueba proporcional.

## Definition of Done para historias
Criterios aceptados satisfechos; pruebas pertinentes ejecutadas y resultados registrados; seguridad/dependencias revisadas según el cambio; documentación/ADR actualizados; sin secretos; revisión completa. Si una comprobación no aplica o no pudo ejecutarse, se explica y no se marca como verificada.

## Decisiones pendientes del propietario
Aprobar/ajustar/rechazar prioridades MoSCoW, umbrales métricos, el alcance de eventos programados y la propuesta de parkour como actividad social inicial. Resolver los asuntos de dominio listados en los documentos de fase 1 antes de convertir historias afectadas en listas para implementar.
