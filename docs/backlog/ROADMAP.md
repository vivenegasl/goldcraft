# Roadmap de ingeniería

**Estado:** fases 0, 1 y 2 cerradas en su alcance aprobado; fase 3 completada en diseño documental. La siguiente es fase 4, verificación controlada en staging OCI, aún bloqueada por las decisiones y comprobaciones previas listadas abajo. No se ha desplegado infraestructura ni instalado plugins.

## Fase 0 — Fundación documental (completada)

Fuentes canónicas, límites del repositorio, SAD inicial, registro de decisiones y riesgos publicados. Evidencia: [auditoría de fundación](../FOUNDATION_AUDIT.md).

## Fase 1 — Descubrimiento y alcance del MVP (completada)

- Modelo de dominio, actores, glosario y contextos candidatos registrados en [dominio y alcance](../product/DOMAIN_AND_MVP.md).
- Alcance completo del brief convertido en 12 historias; cada una incluye actor, resultado, aceptación, dependencias, riesgos y dos escenarios Gherkin (camino feliz y excepción/borde) en [backlog MVP](MVP.md).
- Clasificación MoSCoW y umbrales de activación, retención D1/D7/D30, actividad, concurrencia, rendimiento, disponibilidad, crossplay e integridad aprobados como baseline de evaluación beta en [métricas](../product/MVP_SUCCESS_METRICS.md).
- DoR/DoD y asuntos de dominio pendientes registrados. No se afirma compatibilidad técnica.
- Decisiones de fase 1: [ADR-001](../adr/ADR-001-rpgcore-orquestacion.md) y [ADR-002](../adr/ADR-002-minecraft-26-1-2.md). ADR-002 es histórico y fue supersedido por [ADR-004](../adr/ADR-004-baseline-y-stack-esencial-26-3.md).

## Fase 2 — Investigación tecnológica y arquitectura documental (completada en alcance documental)

**Restricción aprobada:** esta fase consulta documentación y registra decisiones. No instala plugins, ejecuta Paper, prueba clientes ni despliega OCI. Instalación y pruebas Java/Bedrock se trasladan a fase 4 en un staging OCI.

- Se consultaron fuentes de Paper/Java, Geyser/Floodgate, permisos, progresión, NPC/misiones, protección, mazmorras, economía y recursos.
- Se registraron candidatos, soporte declarado, licencias/precio, dependencias, límites y huecos en la [matriz documental](../architecture/PLUGIN_COMPATIBILITY_2026-12-13.md).
- Se identificaron alternativas gratuitas de Scaffolding/Extension y se aceptó no desarrollar un conversor propio antes de evaluar cobertura en staging.
- Se actualizaron SAD, ADRs y riesgos; RPGCore queda restringido a adaptadores/orquestación.
- Se cambió la línea base a 26.1.2 para usar EssentialsX 2.22.0 y BetonQuest 3.2.0 estables; su integración y la propiedad del balance aún requieren decisión y pruebas.
- Para mantener Bedrock en este backend, Geyser requiere ViaVersion porque emula Java 26.3; la ruta Geyser/Floodgate/ViaVersion/Paper queda pendiente de staging.
- **Revisión del 2026-12-14:** por preferencia del propietario, ADR-004 mueve la línea base a Paper 26.3/Java 25 y consolida la recomendación en el [stack esencial](../architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md). No se necesita ViaVersion para Geyser con backend 26.3; RPGSkills se evaluará primero como reemplazo potencial de AuraSkills + MythicMobs, sin confirmar compatibilidad integrada.
- **Salida documental completada:** fuentes primarias y decisiones enlazadas, sin afirmar compatibilidad integrada. Esta fase no hace instalación, pruebas Paper, pruebas de clientes ni despliegue.

## Fase 3 — Seguridad y preparación operativa (diseño documental completado)

- Se publicó el [modelo de amenazas](../security/THREAT_MODEL.md) para identidad, permisos, suplantación, abuso, duplicación, exposición de datos, disponibilidad y recuperación. Es análisis cualitativo; controles aún no están implantados.
- Se publicó el [inventario y análisis preliminar de datos/privacidad](../security/DATA_AND_PRIVACY.md). La evaluación legal final sigue pendiente. La Ley 21.719 se tratará como reforma futura con entrada en vigor el 2027-10-15, tras la modificación de la Ley 21.855.
- Se documentaron roles, acceso, secretos, red, auditoría, monitoreo, backups, metas candidatas RPO/RTO e incidentes en [preparación operativa](../ops/OPERATIONS_READINESS.md).
- Se compararon escenarios de costo y límites para staging en el [plan OCI](../ops/OCI_STAGING_PLAN.md). A1 2 OCPU/12 GB continúa siendo hipótesis; hay una discrepancia publicada entre documentación Always Free y lista de precios que debe verificarse en la tenancy.
- **Salida documental:** diseños, riesgos y puertas de fase 4 están registrados. Vínculo de identidad, dueño del balance, política de datos/menores, retención, tope de gasto, RPO/RTO, cuotas y capacidad siguen pendientes de aprobación o validación. El diseño no significa que staging esté listo ni desplegado.

## Fase 4 — Prototipo y verificación en staging OCI (próxima; no iniciada)

- Tras superar las [puertas de entrada](../ops/OCI_STAGING_PLAN.md#entrada-a-fase-4), instalar el conjunto mínimo aprobado en un entorno staging aislado sobre Paper 26.3/Java 25, siguiendo el [stack esencial](../architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md).
- Probar recorridos Java 26.3 y Bedrock mediante Geyser/Floodgate; añadir ViaVersion solo si se aprueba soporte Java de otras versiones. Validar misiones configurables, claims y pack de recursos si RPGSkills lo necesita.
- Conservar `online-mode=true` como ruta base: Floodgate permite que Bedrock con acceso Bedrock válido entre sin comprar Java. AuthMe `/register` solo se evaluará si existe una necesidad aprobada y una política de acceso compatible; no es sustituto de la autenticación de Minecraft ni se debe asumir que el artefacto mostrado soporta 26.3. Ver [opciones de acceso](../security/PLAYER_AUTHENTICATION_OPTIONS.md).
- Medir rendimiento, concurrencia, estabilidad, latencia y compatibilidad con condiciones registradas. Capturar versiones, configuraciones y logs de prueba.
- Ensayar recuperación de copias en el entorno no productivo; integrar CI para código/configuración propia y análisis de dependencias/secretos si ya hay artefactos propios.
- **Salida:** evidencias reproducibles que confirmen o cambien decisiones y criterios de aceptación. No habilita por sí sola lanzamiento público.

## Fase 5 — Implementación del MVP y beta

- Implementar el alcance aceptado con pruebas unitarias/de integración y recorridos Java/Bedrock reales.
- Completar revisión de seguridad, observabilidad, soporte/moderación y restauración antes de beta cerrada.
- Medir el baseline aprobado, informar muestra/segmentos y tratar resultados pequeños como inconclusos.
- **Salida:** beta evaluable; lanzamiento condicionado a métricas, estabilidad, experiencia y operación.

## Fase 6 — Operación y expansión condicionada

- Evaluar nuevas zonas, sistemas sociales y cosméticos con evidencia de retención, concurrencia, costos y capacidad operativa.
- Reconsiderar Velocity, procesos separados, mazmorras privadas y minijuegos completos solo ante una necesidad demostrable.

## Definition of Ready para historias

Problema/actor identificados; resultado observable; prioridad MoSCoW; dependencias/riesgos conocidos; criterios de aceptación y escenarios Gherkin felices y de excepción; datos/permisos implicados; plan de prueba proporcional.

## Definition of Done para historias

Criterios aceptados satisfechos; pruebas pertinentes ejecutadas y resultados registrados; seguridad/dependencias revisadas según el cambio; documentación/ADR actualizados; sin secretos; revisión completa. Si una comprobación no aplica o no pudo ejecutarse, se explica y no se marca como verificada.

## Decisiones pendientes antes de fase 4

Resolver identidad/vínculo Java/Bedrock y política para clientes sin licencia; dueño de balance/recompensas; rangos, pase, tienda y colaboraciones; inventario, bases y retención; edad/menores y revisión legal; licencias/artefactos aprobados; compatibilidad integrada Paper 26.3/Geyser/Floodgate y plugins; madurez de RPGSkills y GriefPrevention3D; alternativa estable de misiones para 26.3; pack Bedrock; party, muerte/reintentos/abandono de mazmorra; alcance de eventos; tope de gasto y metas de backup/RPO/RTO; home region, cuotas y disponibilidad A1; dispositivos y muestra de pruebas. Mantenerlas en el [registro de decisiones](../adr/DECISIONS.md), la [propuesta de monetización](../product/MONETIZATION_AND_CREATOR_PROGRAM.md) y las [opciones de acceso](../security/PLAYER_AUTHENTICATION_OPTIONS.md). Ningún gasto ni despliegue está autorizado por este plan.
