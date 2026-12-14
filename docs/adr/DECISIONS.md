# Registro de decisiones conocidas y pendientes

El brief v0.4 mantiene la visión de producto. Las decisiones de planificación aprobadas se registran aquí y en ADRs individuales. El soporte declarado por proveedores no equivale a validación integrada.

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
| Versión de juego | Objetivo Minecraft Java/Paper 26.1.2; Paper API Build 74 estable consultada el 2026-12-13. Se priorizan EssentialsX y BetonQuest estables para este objetivo | [ADR-002](ADR-002-minecraft-26-1-2.md); artefacto de servidor y combinación sin probar |
| Scaffolding | Usarlo solo si hay alternativa sin costo; priorizar opciones gratuitas y reservar desarrollo propio como último recurso | [ADR-003](ADR-003-pipeline-recursos-sin-costo.md) |
| Fase 2 | Investigación documental únicamente; instalar plugins y probar clientes en fase 4, en staging OCI | Aprobado por el propietario; documentación cerrada |
| Flujo de acceso | Mantener el ingreso normal fluido, sin registro/contraseña propia si no existe una necesidad aprobada; el enlace Java/Bedrock sería optativo y simple, mediante comandos conocidos | Preferencia del propietario; 2026-12-14. La elección de autenticación y vínculo sigue pendiente |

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

- Confirmar el propietario del balance y las reglas de recompensa; EssentialsX 2.22.0 es candidato para economía/utilidades y BetonQuest 3.2.0 para misiones en 26.1.2, sin combinación validada.
- Compatibilidad integrada Paper/plugins/Geyser/ViaVersion, licencia y costo finales, dependencias y política de actualizaciones.
- Alternativa gratuita de conversión Bedrock; contrato y límite de datos/API para integraciones de RPGCore.
- Costos, cuotas y capacidad de OCI; recuperación, monitoreo y pruebas de restauración.
- Modelo detallado de datos y contratos de plugin; el modelo de amenazas y el inventario de datos son documentales, sin validación externa o controles implantados.

## Propuestas de fase 3 pendientes de aprobación

| Tema | Propuesta para revisión | Estado / referencia |
|---|---|---|
| Vínculo Java/Bedrock | Preferir el vínculo opcional de Floodgate (`/linkaccount` y código; `/unlinkaccount`) si compartir progreso se aprueba; el acceso normal no depende del vínculo y no se exige una contraseña propia | Pendiente de consentimiento, efecto sobre datos de jugador y validación en fase 4; [modelo de amenazas](../security/THREAT_MODEL.md), [revisión de plugins](../architecture/FRIEND_SERVER_PLUGIN_REVIEW_2026-12-14.md) |
| Balance y recompensas | EssentialsX como único dueño candidato del balance; VaultUnlocked como puente API; BetonQuest emite recompensas usando la misma economía; RPGCore no crea economía ni ledger paralelo | Pendiente de aprobación y pruebas de atomicidad/idempotencia; no es ADR aceptado |
| Privacidad y menores | Minimizar datos, no pedir fecha de nacimiento por defecto, usar datos sintéticos en staging y revisar legalmente antes de beta pública; asumir que podrían participar menores hasta aprobar política | Pendiente de política, inventario real y revisión legal; [datos y privacidad](../security/DATA_AND_PRIVACY.md) |
| Presupuesto OCI | Preferir Always Free si la cuenta califica/capacidad existe; USD 40/mes como tope provisional propuesto para staging incluyendo servicios adicionales | No aprobado; no crear recursos pagados antes de aprobación; [plan de staging](../ops/OCI_STAGING_PLAN.md) |
| Continuidad | RPO ≤24 h y RTO ≤8 h como metas candidatas sujetas a costo y restauración medida | No aprobadas ni demostradas; [preparación operativa](../ops/OPERATIONS_READINESS.md) |

Estas propuestas no sustituyen decisiones registradas como aceptadas. Las incertidumbres de tenancy, costos, privacidad, edad, backup y compatibilidad constituyen puertas de entrada de fase 4.

## ADRs individuales

- [ADR-001 — RPGCore como orquestador](ADR-001-rpgcore-orquestacion.md)
- [ADR-002 — Minecraft Java/Paper 26.1.2](ADR-002-minecraft-26-1-2.md)
- [ADR-003 — Pipeline Bedrock sin costo para Scaffolding/Extension](ADR-003-pipeline-recursos-sin-costo.md)
