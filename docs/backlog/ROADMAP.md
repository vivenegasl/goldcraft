# Roadmap inicial de ingeniería

**Estado:** propuesta de secuencia; sin fechas ni autorización de despliegue. Las prioridades ordenan trabajo y no equivalen a decisiones técnicas aprobadas.

## Fase 0 — Fundación documental (completada)
- **Must:** fuentes canónicas, límites del repositorio, índice, SAD inicial, registro de decisiones y riesgos.
- **Salida:** documentación trazable publicada, sin compatibilidades técnicas asumidas. Evidencia: [auditoría de fundación](../FOUNDATION_AUDIT.md).

## Fase 1 — Descubrimiento y alcance del MVP (en preparación)
- **Must:** acordar actores, glosario ubicuo y límites de contextos (mundo/protección, progresión, economía, contenido, identidad/crossplay y operaciones).
- **Must:** preservar el alcance de lanzamiento del brief y priorizarlo con MoSCoW; separar requisitos, hipótesis y métricas propuestas.
- **Must:** especificar historias con criterios de aceptación, dependencias/riesgos, DoR/DoD y al menos dos escenarios Gherkin (camino feliz y borde/excepción).
- **Must:** proponer métricas y umbrales para activación, retención, actividad, concurrencia, estabilidad y recorridos Java/Bedrock; quedan sujetos a aprobación del propietario.
- **Salida:** modelo de dominio y backlog documental trazables al brief. Sin minijuegos completos ni decisiones técnicas inferidas.

## Fase 2 — Verificación tecnológica y arquitectura
- **Must:** revisar fuentes oficiales de Paper, Java, Geyser/Floodgate, Nexo, Scaffolding y demás componentes candidatos; registrar fecha, compatibilidad declarada, licencias, dependencias y límites.
- **Must:** distinguir declaraciones de proveedores de pruebas propias; probar combinaciones exactas en entorno controlado antes de adoptarlas.
- **Must:** completar SAD/C4 y contratos entre RPGCore, plugins y persistencia; identificar dueño de datos y comportamiento.
- **Must:** abrir ADRs numerados para decisiones con alternativas y consecuencias; no fijar versiones Minecraft/Paper/Java sin verificación.
- **Salida:** arquitectura sustentada para prototipo, con incertidumbres visibles.

## Fase 3 — Seguridad y preparación operativa
- **Must:** modelar amenazas específicas del juego: suplantación Java/Bedrock, abuso de permisos, duplicación de objetos, fraude económico, exposición de datos y denegación de servicio.
- **Must:** definir mínimo privilegio, secretos, datos personales, auditoría económica/administrativa, límites de confianza y controles de plugins.
- **Must:** verificar cuotas, costos y región OCI; medir carga representativa antes de dimensionar. A1 2 OCPU/12 GB sigue siendo hipótesis.
- **Must:** definir backups, retención, recuperación, monitoreo, staging y rollback; no declarar continuidad verificada hasta ensayar restauración.
- **Salida:** revisión de amenazas y operación, sin infraestructura productiva desplegada.

## Fase 4 — Prototipo técnico y evidencia
- **Must:** validar conexión Java y Bedrock en clientes/controles objetivo, pipeline de recursos y flujos críticos del MVP.
- **Must:** medir rendimiento, concurrencia, estabilidad y latencia con carga acordada; registrar entorno y resultados.
- **Should:** automatizar CI para código/configuración propia, pruebas pertinentes y análisis de dependencias/secretos.
- **Salida:** evidencia que confirme o cambie decisiones de arquitectura y criterios de aceptación.

## Fase 5 — Implementación de MVP y beta
- **Must:** implementar el alcance aceptado con pruebas unitarias/de integración, pruebas reales Java/Bedrock y controles contra duplicación/fraude.
- **Must:** completar revisión de seguridad, observabilidad, soporte/moderación y restauración antes de beta cerrada.
- **Salida:** beta evaluable; lanzamiento condicionado a estabilidad, experiencia, moderación y métricas aprobadas.

## Fase 6 — Operación y expansión condicionada
- **Should:** decidir nuevas zonas, sistemas sociales y cosméticos con evidencia de retención, concurrencia, costos y capacidad operativa.
- **Could:** evaluar Velocity, procesos separados, mazmorras privadas y minijuegos completos solo ante necesidad demostrable.
- **Won’t durante la fundación:** despliegue OCI, instalación de plugins, código de servidor, varias regiones o modalidades competitivas.

## Definition of Ready para historias
Problema/actor identificados; resultado observable; alcance y prioridad MoSCoW; dependencias/riesgos conocidos; criterios de aceptación y escenarios Gherkin felices y de excepción; datos/permisos implicados; plan de prueba proporcional.

## Definition of Done para historias
Criterios aceptados satisfechos; pruebas pertinentes ejecutadas y resultados registrados; seguridad/dependencias revisadas según el cambio; documentación/ADR actualizados; sin secretos; revisión completa. Si una comprobación no aplica o no pudo ejecutarse, se explica y no se marca como verificada.

## Próximo paso
Cerrar la propuesta documental de fase 1 y someter alcance MoSCoW y umbrales métricos a aprobación del propietario. Después, verificar técnicamente el stack en fase 2.
