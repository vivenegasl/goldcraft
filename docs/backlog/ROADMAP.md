# Roadmap inicial de ingeniería

**Estado:** propuesta de secuencia; sin fechas ni autorización de despliegue. Las prioridades ordenan trabajo y no equivalen a decisiones técnicas aprobadas.

## Fase 0 — Fundación documental (en curso)
- **Must:** mantener fuentes canónicas, límites del repositorio, índice, SAD inicial, registro de decisiones y riesgos.
- **Salida:** documentos revisables; cada afirmación distingue brief, propuesta e información verificada.

## Fase 1 — Descubrimiento y alcance del MVP
- **Must:** acordar actores, glosario ubicuo y límites de contextos (mundo/protección, progresión, economía, contenido, identidad/crossplay y operaciones).
- **Must:** definir la primera experiencia y recortar alcance con MoSCoW; separar requisito, hipótesis y criterio de éxito del producto.
- **Must:** convertir necesidades priorizadas en historias con criterios de aceptación, DoR/DoD y al menos dos escenarios Gherkin (camino feliz y borde/excepción).
- **Salida:** backlog inicial trazable al brief, sin prometer minijuegos ni funcionalidades sin validar.

## Fase 2 — Verificación tecnológica y arquitectura
- **Must:** revisar fuentes oficiales de Paper, Java, Geyser/Floodgate, Nexo, Scaffolding y demás componentes candidatos; registrar fecha, versiones compatibles declaradas, licencias, dependencias y límites.
- **Must:** distinguir documentación de proveedor de pruebas propias; probar compatibilidad de versiones exactas en entorno aislado antes de adoptarlas.
- **Must:** completar SAD/C4 y contratos entre RPGCore, plugins y persistencia; identificar dueño de cada dato y comportamiento.
- **Must:** abrir ADRs numerados para decisiones con alternativas y consecuencias; no fijar versiones Minecraft/Paper/Java de antemano.
- **Salida:** arquitectura aprobada para prototipo, con incertidumbres visibles y ninguna compatibilidad asumida.

## Fase 3 — Seguridad y preparación operativa
- **Must:** modelar amenazas específicas del juego: suplantación Java/Bedrock, abuso de permisos, manipulación/duplicación de objetos, fraude económico, exposición de datos y denegación de servicio.
- **Must:** definir mínimo privilegio, secretos, datos personales, auditoría de transacciones y acciones administrativas, límites de confianza y controles de plugins.
- **Must:** verificar cuotas/costo/región OCI y medir carga representativa antes de dimensionar; A1 2 OCPU/12 GB es solo hipótesis.
- **Must:** definir backups, retención, recuperación, monitoreo, staging y rollback; no considerar continuidad validada hasta ensayar restauración.
- **Salida:** revisión de amenazas y operación; sin infraestructura productiva desplegada.

## Fase 4 — Prototipo técnico y evidencia
- **Must:** validar conexión Java y Bedrock en clientes/controles objetivo, pipeline de recursos y flujos críticos del MVP.
- **Must:** medir rendimiento, concurrencia, estabilidad y latencia con carga acordada; registrar entorno y resultados.
- **Should:** automatizar CI para compilación, pruebas pertinentes y análisis de dependencias/secretos antes de integrar código propio.
- **Salida:** evidencia que confirme o cambie decisiones del SAD/ADRs y criterios de aceptación.

## Fase 5 — Implementación de MVP y beta
- **Must:** implementar solo el alcance aceptado con pruebas unitarias/de integración, pruebas reales Java/Bedrock y controles de economía/duplicación.
- **Must:** completar revisión de seguridad, observabilidad, soporte/moderación y restauración antes de beta cerrada.
- **Salida:** beta evaluable; lanzamiento depende de estabilidad, experiencia, moderación y métricas acordadas.

## Fase 6 — Operación y expansión condicionada
- **Should:** decidir nuevas zonas, sistemas sociales y cosméticos con evidencia de retención, concurrencia, costos y capacidad operativa.
- **Could:** evaluar Velocity, procesos separados, instancias privadas de mazmorra y minijuegos completos solo ante necesidad demostrable.
- **Won’t en la fundación:** despliegue OCI, instalación de plugins, código de servidor, varias regiones o modalidades competitivas.

## Definition of Ready para iniciar una historia
Problema/actor identificados; resultado observable; alcance y prioridad MoSCoW; dependencias/riesgos conocidos; criterios de aceptación y escenarios Gherkin felices y de excepción; datos y permisos implicados; plan de prueba proporcional.

## Definition of Done para una historia
Criterios aceptados satisfechos; pruebas pertinentes ejecutadas y resultados registrados; seguridad y dependencias revisadas según el cambio; documentación/ADR actualizados; sin secretos; revisión de cambios completa. Si una comprobación no aplica o no pudo ejecutarse, se explica y no se marca como verificada.

## Próximo paso concreto
Completar descubrimiento del MVP y verificar el stack candidato con documentación oficial; después registrar ADRs sustentados y construir el backlog implementable.
