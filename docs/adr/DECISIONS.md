# Registro de decisiones conocidas y pendientes

El brief v0.3 mantiene la visión de producto. Las decisiones de planificación aprobadas se registran aquí y en ADRs individuales. El soporte declarado por proveedores no equivale a validación integrada.

## Aceptadas por el propietario

| Tema | Decisión | Estado / referencia |
|---|---|---|
| Mercado | Chile primero; expansión a México condicionada a validación | Brief §§1–2 |
| Experiencia | Survival RPG central; minijuegos completos después de validar | Brief §§3–4, 7 |
| Crossplay | Mundo y progresión compartidos Java/Bedrock | Brief §§1, 8; comportamiento pendiente de validar |
| Monetización | Cosmética y membresías sin pay-to-win | Brief §11; revisión comercial/legal pendiente |
| Topología | Un proceso Paper inicial; Velocity y separación solo ante necesidad demostrable | Brief §§9, 14 |
| Alcance MVP | Conservar el alcance de lanzamiento del brief y priorizar con MoSCoW | [Backlog MVP](../backlog/MVP.md); aprobado el 2026-12-13 |
| Métricas MVP | Aprobar los umbrales propuestos como baseline de evaluación beta, sin tratarlos como benchmarks ni capacidad prometida | [Métricas](../product/MVP_SUCCESS_METRICS.md); aprobado el 2026-12-13 |
| RPGCore | Capa de orquestación e integración entre plugins; no añade funciones de juego ni duplica capacidades | [ADR-001](ADR-001-rpgcore-orquestacion.md) |
| Versión de juego | Objetivo Minecraft Java/Paper 26.3; candidato de servidor Paper 26.3 Build #277 consultado el 2026-12-13 | [ADR-002](ADR-002-minecraft-26-3.md); combinación sin probar |
| Scaffolding | Usarlo solo si hay alternativa sin costo; priorizar opciones gratuitas y reservar desarrollo propio como último recurso | [ADR-003](ADR-003-pipeline-recursos-sin-costo.md) |
| Fase 2 | Investigación documental únicamente; instalar plugins y probar clientes en fase 4, en staging OCI | Aprobado por el propietario; documentación cerrada |

## Completadas

- Fase 0: fundación documental y auditoría de cierre, en [FOUNDATION_AUDIT.md](../FOUNDATION_AUDIT.md).
- Fase 1: modelo de dominio, backlog con 12 historias y 24 escenarios Gherkin, prioridades MoSCoW y baseline de métricas aprobados.

## Pendiente de definición de producto antes de fase 4

- Identidad canónica y vínculo de cuentas Java/Bedrock; qué progreso se comparte por identidad/personaje.
- Propietario del balance, moneda y recompensas; reglas de transferencia, idempotencia y auditoría.
- Party; muerte, reintento, desconexión y abandono de la mazmorra.
- Alcance final de la actividad social, calendario de eventos y recompensas.
- Plataformas/dispositivos y muestra mínima para la beta.

## Pendiente de resolución técnica

- Artefactos estables para misiones y economía que declaren soporte para 26.3; candidatos y vacíos en [matriz documental](../architecture/PLUGIN_COMPATIBILITY_2026-12-13.md).
- Compatibilidad integrada Paper/plugins/Geyser, licencia y costo finales, dependencias y política de actualizaciones.
- Alternativa gratuita de conversión Bedrock; contrato y límite de datos/API para integraciones de RPGCore.
- Costos, cuotas y capacidad de OCI; recuperación, monitoreo y pruebas de restauración.
- Modelo de datos, amenazas, seguridad, privacidad, persistencia y contratos de plugin.

## ADRs individuales

- [ADR-001 — RPGCore como orquestador](ADR-001-rpgcore-orquestacion.md)
- [ADR-002 — Minecraft Java/Paper 26.3](ADR-002-minecraft-26-3.md)
- [ADR-003 — Pipeline Bedrock sin costo para Scaffolding/Extension](ADR-003-pipeline-recursos-sin-costo.md)
