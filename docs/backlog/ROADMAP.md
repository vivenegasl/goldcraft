# Roadmap de ingeniería

**Estado:** fases 0 y 1 completadas; fase 2 planificada como investigación documental. Sin fechas ni despliegues autorizados en esta etapa. La revisión de compatibilidad de ejecución, instalación de plugins y pruebas de clientes queda para fase 4 en staging OCI.

## Fase 0 — Fundación documental (completada)

Fuentes canónicas, límites del repositorio, SAD inicial, registro de decisiones y riesgos publicados. Evidencia: [auditoría de fundación](../FOUNDATION_AUDIT.md).

## Fase 1 — Descubrimiento y alcance del MVP (completada)

- Modelo de dominio, actores, glosario y contextos candidatos registrados en [dominio y alcance](../product/DOMAIN_AND_MVP.md).
- Alcance completo del brief convertido en 12 historias; cada una incluye actor, resultado, aceptación, dependencias, riesgos y dos escenarios Gherkin (camino feliz y excepción/borde) en [backlog MVP](MVP.md).
- Clasificación MoSCoW y umbrales de activación, retención D1/D7/D30, actividad, concurrencia, rendimiento, disponibilidad, crossplay e integridad aprobados como baseline de evaluación beta en [métricas](../product/MVP_SUCCESS_METRICS.md).
- DoR/DoD y asuntos de dominio pendientes registrados. No se afirma compatibilidad técnica.
- Decisiones de fase 1: [ADR-001](../adr/ADR-001-rpgcore-orquestacion.md) y [ADR-002](../adr/ADR-002-minecraft-26-3.md).

## Fase 2 — Investigación tecnológica y arquitectura documental (planificada)

**Restricción aprobada:** esta fase consulta documentación y registra decisiones. No instala plugins, ejecuta Paper, prueba clientes ni despliega OCI. Instalación y pruebas Java/Bedrock se trasladan a fase 4 en un staging OCI.

- Consultar documentación oficial de Paper, Java, Geyser/Floodgate, RPG y economía, NPC/misiones, protección, mazmorras y pipeline de recursos.
- Registrar en una matriz de compatibilidad las versiones candidatas, versión Minecraft declarada, licencias/precio, dependencias, límites y vacíos; distinguir soporte declarado de pruebas propias.
- Investigar alternativas gratuitas de Scaffolding/Extension. No desarrollar código propio hasta documentar por qué las alternativas gratuitas no cubren el flujo.
- Aclarar límites de RPGCore y contratos tentativos; actualizar SAD, ADRs y riesgos sin diseñar funciones propias.
- Identificar brechas sin candidato estable para 26.3, especialmente economía y misiones, y conservarlas como decisiones pendientes.
- **Salida documental:** fuentes primarias enlazadas, decisiones y riesgos actualizados, sin afirmar compatibilidad integrada. La aceptación técnica final requiere fase 4.

## Fase 3 — Seguridad y preparación operativa (siguiente)

- Modelar amenazas: identidad Java/Bedrock, permisos, suplantación, abuso de NPC/comandos, duplicación, fraude económico, exposición de datos y denegación de servicio.
- Definir dueño de identidad, recompensas y moneda; política de datos, auditoría, retención, roles administrativos y secretos.
- Evaluar costos, cuotas y disponibilidad OCI en Chile Central; A1 2 OCPU/12 GB sigue como hipótesis, no como capacidad prometida.
- Diseñar backups, alcance, retención, RPO/RTO, restauración no productiva, monitoreo, límites de confianza y rollback. No declarar restauración probada antes del ensayo.
- Definir criterios de entrada y configuración del staging OCI para fase 4; no desplegar todavía.
- **Salida:** riesgos tratados o aceptados, decisiones de datos y seguridad registradas, staging listo en diseño y plan de verificación aprobado.

## Fase 4 — Prototipo y verificación en staging OCI

- Instalar el conjunto mínimo de plugins aprobados en un entorno staging aislado sobre Paper 26.3.
- Probar combinaciones exactas con clientes Java y Bedrock, incluidos los recorridos MVP y los dispositivos acordados; verificar pipeline y mappings de recursos.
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

Resolver identidad y vinculación Java/Bedrock; propietario de balance/recompensas; opción estable de misiones para 26.3; plugins y licencias aprobados; alternativa gratuita del pipeline; party, muerte/reintentos/abandono de mazmorra; alcance de eventos; presupuesto y cuotas OCI; dispositivos y muestra de pruebas. Mantenerlas en el [registro de decisiones](../adr/DECISIONS.md).
