# Roadmap de ingeniería

**Estado al 2026-12-15:** fases 0–3 completas en su alcance acordado. Fase 4 tiene Compose, imagen/digest, JARs y hashes, perfiles y CI versionados; se probó el arranque local de Paper 26.1.2. La evaluación de RPGSkills encontró errores y está bloqueada; Citizens + BetonQuest cargaron, pero aún no hay prueba de misiones. Trivy reporta 45 críticos y 581 altos en la imagen ARM64, por lo que el despliegue está bloqueado. OCI no se ha provisionado; la puerta de Always Free, cuota libre, capacidad y costo USD 0 no puede verificarse desde este entorno. Evidencia: [informe de pruebas locales](../ops/LOCAL_STAGING_VALIDATION_2026-12-15.md).

## Fase 0 — Fundación documental (completada)

Fuentes canónicas, límites del repositorio, SAD inicial, registro de decisiones y riesgos publicados. Evidencia: [auditoría de fundación](../FOUNDATION_AUDIT.md).

## Fase 1 — Descubrimiento y alcance del MVP (completada)

- Modelo de dominio, actores, glosario y contextos candidatos registrados en [dominio y alcance](../product/DOMAIN_AND_MVP.md).
- Alcance completo del brief convertido en 12 historias; cada una incluye actor, resultado, aceptación, dependencias, riesgos y dos escenarios Gherkin (camino feliz y excepción/borde) en [backlog MVP](MVP.md).
- Clasificación MoSCoW y umbrales de activación, retención D1/D7/D30, actividad, concurrencia, rendimiento, disponibilidad, crossplay e integridad aprobados como baseline de evaluación beta en [métricas](../product/MVP_SUCCESS_METRICS.md).
- DoR/DoD y asuntos de dominio pendientes registrados. No se afirma compatibilidad técnica.
- Decisiones de fase 1: [ADR-001](../adr/ADR-001-rpgcore-orquestacion.md) y [ADR-002](../adr/ADR-002-minecraft-26-1-2.md). ADR-002 fue supersedido primero por ADR-004; [ADR-006](../adr/ADR-006-paper-26-1-2-plugin-compatibility.md) restableció 26.1.2 el 2026-12-15.

## Fase 2 — Investigación tecnológica y arquitectura documental (completada en alcance documental)

**Restricción aprobada:** esta fase consulta documentación y registra decisiones. No instala plugins, ejecuta Paper, prueba clientes ni despliega OCI. Instalación y pruebas Java/Bedrock se trasladan a fase 4 en un staging OCI.

- Se consultaron fuentes de Paper/Java, Geyser/Floodgate, permisos, progresión, NPC/misiones, protección, mazmorras, economía y recursos.
- Se registraron candidatos, soporte declarado, licencias/precio, dependencias, límites y huecos en la [matriz documental](../architecture/PLUGIN_COMPATIBILITY_2026-12-13.md).
- Se identificaron alternativas gratuitas de Scaffolding/Extension y se aceptó no desarrollar un conversor propio antes de evaluar cobertura en staging.
- Se actualizaron SAD, ADRs y riesgos; RPGCore queda restringido a adaptadores/orquestación.
- Se cambió la línea base a 26.1.2 para usar EssentialsX 2.22.0 y BetonQuest 3.2.0 estables; su integración y la propiedad del balance aún requieren decisión y pruebas.
- Para mantener Bedrock en este backend, Geyser requiere ViaVersion porque emula Java 26.3; la ruta Geyser/Floodgate/ViaVersion/Paper queda pendiente de staging.
- **Revisión del 2026-12-14:** ADR-004 movió la línea base a Paper 26.3/Java 25; ese registro queda histórico. **Revisión del 2026-12-15:** por solicitud del propietario, ADR-006 vuelve a Paper 26.1.2/Java 25; se fijan RPGSkills 1.0.20 y BetonQuest estable 3.2.0 para ese parche, y ViaVersion 5.13.0 para Geyser. El [stack vigente](../architecture/ESSENTIAL_PLUGIN_STACK_2026-12-15.md) y sus hashes no prueban compatibilidad integrada.
- **Salida documental completada:** fuentes primarias y decisiones enlazadas, sin afirmar compatibilidad integrada. Esta fase no hace instalación, pruebas Paper, pruebas de clientes ni despliegue.

## Fase 3 — Seguridad y preparación operativa (diseño documental completado)

- Se publicó el [modelo de amenazas](../security/THREAT_MODEL.md) para identidad, permisos, suplantación, abuso, duplicación, exposición de datos, disponibilidad y recuperación. Es análisis cualitativo; controles aún no están implantados.
- Se publicó el [inventario y análisis preliminar de datos/privacidad](../security/DATA_AND_PRIVACY.md). La evaluación legal final sigue pendiente. La Ley 21.719 se tratará como reforma futura con entrada en vigor el 2027-10-15, tras la modificación de la Ley 21.855.
- Se documentaron roles, acceso, secretos, red, auditoría, monitoreo, backups, metas candidatas RPO/RTO e incidentes en [preparación operativa](../ops/OPERATIONS_READINESS.md).
- Se compararon escenarios de costo y límites para staging en el [plan OCI](../ops/OCI_STAGING_PLAN.md). A1 2 OCPU/12 GB continúa siendo hipótesis; hay una discrepancia publicada entre documentación Always Free y lista de precios que debe verificarse en la tenancy.
- **Salida documental:** diseños, riesgos y puertas de fase 4 están registrados. Vínculo de identidad, dueño del balance, política de datos/menores, retención, tope de gasto, RPO/RTO, cuotas y capacidad siguen pendientes de aprobación o validación. El diseño no significa que staging esté listo ni desplegado.

## Fase 4 — Prototipo y verificación en staging OCI (en preparación; despliegue bloqueado)

- **Preparado localmente:** [Compose](../../deploy/oci/staging/compose.yaml) usa volúmenes nuevos para Paper 26.1.2 build 74, Java 25, límites de recursos, RCON apagado y puertos Java/Bedrock. Paper e imagen están fijados por hash/digest.
- **Preparado localmente:** [manifiesto](../../deploy/oci/staging/plugins.manifest.json) y descargador que verifica hashes de AuthMe, Geyser/Floodgate/ViaVersion, LuckPerms, EssentialsX, RPGSkills 1.0.20, GriefPrevention3D, Citizens, BetonQuest 3.2.0 y VaultUnlocked. Los JAR no se versionan.
- **Autenticación de staging:** decisión del propietario para AuthMe `/register`, `/login` y sesiones con `online-mode=false`, acceso restringido a testers. Se conserva el riesgo de suplantación y el conflicto con Usage Guidelines; no equivale a política aprobada para beta pública.
- **Misiones:** RPGSkills 1.0.20 falló en el arranque local pese a declarar 26.1.2 y queda bloqueado hasta corrección. Citizens módulo v26_1_R1 + BetonQuest estable 3.2.0 cargaron en perfil y volumen separados; las misiones no se configuraron ni jugaron.
- **Seguridad de imagen:** el escaneo Trivy del digest ARM64 fijado halló 45 vulnerabilidades críticas y 581 altas; la compuerta de CI bloquea el despliegue hasta resolver los críticos y revisar las altas.
- **Bloqueo OCI:** no se pudo consultar la tenancy desde este entorno. Antes de crear la VM, confirmar home region, elegibilidad, cuota A1 libre, capacidad y costo USD 0 para todos los recursos. Si falta cualquiera, detenerse sin usar alternativas pagadas. Detalle en el [runbook](../ops/OCI_STAGING_PLAN.md).
- **Pendiente tras las puertas de seguridad y costo:** resolver/revisar Trivy; verificar tenancy Always Free, cuota, capacidad y costo USD 0; desplegar Ubuntu 24.04 ARM64 y Docker Engine/Compose; limitar SSH y juego a testers; probar clientes Java/Bedrock, login, permisos, economía y misiones por separado; probar copia/restauración sintética; registrar TPS/MSPT, memoria y desconexiones.
- **Salida:** evidencias reproducibles que confirmen o cambien decisiones. La prueba solo caracteriza la VM medida; no promete capacidad de lanzamiento ni abre por sí sola una beta pública.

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

## Pendientes de producto y validación

La tenancy aún debe demostrar región de inicio/cuota/capacidad/costo cero antes de crear recursos. Para beta siguen pendientes: revisión del acceso/offline-mode y política pública, propietario final del balance, precios/tienda y reglas de monetización, datos/retención/menores y revisión legal, estabilidad de plugins/claims, misiones configurables para 26.1.2, pack Bedrock, party y reglas de mazmorra, eventos, backups/RPO/RTO, dispositivos y muestra de pruebas. El estado de cada asunto está en el [registro de decisiones](../adr/DECISIONS.md), la [propuesta de monetización](../product/MONETIZATION_AND_CREATOR_PROGRAM.md), el [plan OCI](../ops/OCI_STAGING_PLAN.md) y los documentos de seguridad. No usar recursos pagados.
