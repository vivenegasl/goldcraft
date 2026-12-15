# Registro de decisiones conocidas y pendientes

El brief v0.6 mantiene la visión y alcance de producto. Las decisiones de planificación aprobadas se registran aquí y en ADRs individuales. El soporte declarado por proveedores no equivale a validación integrada.

## Aceptadas por el propietario

| Tema | Decisión | Estado / referencia |
|---|---|---|
| Mercado | Chile primero; expansión a México condicionada a validación | Brief §§1–2 |
| Experiencia | Survival RPG central; minijuegos completos después de validar | Brief §§3–4, 7 |
| Crossplay | Mundo y progresión compartidos Java/Bedrock | Brief §§1, 8; comportamiento pendiente de validar |
| Monetización | Compras voluntarias sin pay-to-win: rangos de apoyo, cosméticos y pase de temporada; colaboración con creadores como canal de adquisición | Brief §§11–12; detalle de precio, temporada, beneficios, pagos a creadores y tienda pendiente; [propuesta de monetización](../product/MONETIZATION_AND_CREATOR_PROGRAM.md) |
| Topología | Un proceso Paper inicial; Velocity y separación solo ante necesidad demostrable | Brief §§9, 14 |
| Alcance MVP | Conservar el alcance de lanzamiento del brief y priorizar con MoSCoW | [Backlog MVP](../backlog/MVP.md); aprobado el 2026-12-13 |
| Métricas MVP | Aprobar los umbrales propuestos como baseline de evaluación beta, sin tratarlos como benchmarks ni capacidad prometida | [Métricas](../product/MVP_SUCCESS_METRICS.md); aprobado el 2026-12-13 |
| RPGCore | Capa de orquestación e integración entre plugins; no añade funciones de juego ni duplica capacidades | [ADR-001](ADR-001-rpgcore-orquestacion.md) |
| Versión de juego | Minecraft Java/Paper 26.1.2 y Java 25 para usar versiones de plugin que declaran este parche; ViaVersion permite Geyser 26.3 | [ADR-006](ADR-006-paper-26-1-2-plugin-compatibility.md) supersede ADR-004; integración y build antiguo aún requieren pruebas |
| Scaffolding | Usarlo solo si hay alternativa sin costo; priorizar opciones gratuitas y reservar desarrollo propio como último recurso | [ADR-003](ADR-003-pipeline-recursos-sin-costo.md) |
| Fase 2 | Investigación documental únicamente; instalar plugins y probar clientes en fase 4, en staging OCI | Aprobado por el propietario; documentación cerrada |
| Acceso al staging | Probar AuthMe 6.0.1 con `/register`, `/login`, sesiones y `online-mode=false`; mantener comandos habituales y acceso privado a testers | Solo alcance de staging por decisión del propietario. Tiene riesgo de suplantación y conflicto con las [Usage Guidelines](https://www.minecraft.net/en-us/usage-guidelines); política de beta pública pendiente. Ver [opciones de acceso](../security/PLAYER_AUTHENTICATION_OPTIONS.md) |
| Contenedores del staging | Docker Compose, un proceso Paper y volumen persistente `/data`; sin Kubernetes, base de datos aparte o panel | [ADR-005](ADR-005-staging-docker-compose.md); configuración preparada, despliegue no ejecutado |
| Presupuesto OCI | Solo Always Free; detenerse si falta cuota/capacidad o costo USD 0 | Home region, cuota, capacidad y costo real no se pueden consultar desde este entorno. No usar recursos pagados; ver [runbook](../ops/OCI_STAGING_PLAN.md) |
| Evaluación de misiones | RPGSkills 1.0.20 frente a Citizens snapshot + BetonQuest estable 3.2.0 en perfiles/datos separados | RPGSkills produjo errores en el arranque y queda bloqueado. Citizens/BetonQuest cargaron en arranque limpio y reinicio; las misiones aún no se probaron. No duplicar recompensas. Ver [informe local](../ops/LOCAL_STAGING_VALIDATION_2026-12-15.md) |

## Completadas

- Fase 0: fundación documental y auditoría de cierre, en [FOUNDATION_AUDIT.md](../FOUNDATION_AUDIT.md).
- Fase 1: modelo de dominio, backlog con 12 historias y 24 escenarios Gherkin, prioridades MoSCoW y baseline de métricas aprobados.

## Pendiente de definición de producto antes de fase 4

- Identidad canónica y vínculo de cuentas Java/Bedrock; qué progreso se comparte por identidad/personaje.
- Propietario del balance, moneda y recompensas; reglas de transferencia, idempotencia y auditoría.
- Party; muerte, reintento, desconexión y abandono de la mazmorra.
- Alcance final de la actividad social, calendario de eventos y recompensas.
- Plataformas/dispositivos y muestra mínima para la beta.
- La política para beta pública sigue pendiente. La prueba privada de AuthMe no resuelve ni elimina el conflicto con las Usage Guidelines; AuthMe `/register` no certifica licencia ni propiedad de nombre.

## Pendiente de resolución técnica

- Confirmar el propietario del balance y las reglas de recompensa; EssentialsX Core queda como proveedor único candidato y VaultUnlocked solo como puente.
- Compatibilidad funcional Paper 26.1.2/plugins/Geyser/Floodgate/ViaVersion: arranque local confirmado parcialmente; revisar nuevos builds de Paper posteriores al estable 74 (2026-07-06), licencias y reglas de actualización. Trivy detectó críticos/altos y bloquea el digest actual.
- RPGSkills 1.0.20 queda bloqueado por errores observados al iniciar Paper 26.1.2; solicitar corrección al proveedor antes de probar su cobertura, licencia/pack o compararlo con otras alternativas.
- Confirmar continuidad, configuración y migración de GriefPrevention3D 19.3.2 para claims en 26.1.2. No adoptar SimpleGroupsAndClaims en el producto comercial sin licencia clara.
- Probar misiones narrativas con Citizens módulo v26_1_R1 y BetonQuest estable 3.2.0; el soporte declarado no garantiza integración.
- Alternativa gratuita de conversión Bedrock; contrato y límite de datos/API para integraciones de RPGCore.
- Costos, cuotas y capacidad de OCI; recuperación, monitoreo y pruebas de restauración.
- Modelo detallado de datos y contratos de plugin; el modelo de amenazas y el inventario de datos son documentales, sin validación externa o controles implantados.

## Propuestas de fase 3 pendientes de aprobación

| Tema | Propuesta para revisión | Estado / referencia |
|---|---|---|
| Vínculo Java/Bedrock | Preferir el vínculo opcional de Floodgate (`/linkaccount` y código; `/unlinkaccount`) si compartir progreso se aprueba; el acceso normal no depende del vínculo y no se exige una contraseña propia | Pendiente de consentimiento, efecto sobre datos de jugador y validación en fase 4; [modelo de amenazas](../security/THREAT_MODEL.md), [revisión de plugins](../architecture/FRIEND_SERVER_PLUGIN_REVIEW_2026-12-14.md) |
| Balance y recompensas | EssentialsX como único dueño candidato del balance; VaultUnlocked como puente API solo si se requiere; RPGCore no crea economía ni ledger paralelo | Pendiente de definición del propietario y pruebas de atomicidad/idempotencia |
| Privacidad y menores | Minimizar datos, no pedir fecha de nacimiento por defecto, usar datos sintéticos en staging y revisar legalmente antes de beta pública; asumir que podrían participar menores hasta aprobar política | Pendiente de política, inventario real y revisión legal; [datos y privacidad](../security/DATA_AND_PRIVACY.md) |
| Presupuesto OCI | Usar solo recursos con marca Always Free y costo total USD 0; detenerse ante cuota/capacidad insuficiente | Aceptado por el propietario. Precomprobación de la tenancy aún no disponible en este entorno; no crear recursos. [Plan de staging](../ops/OCI_STAGING_PLAN.md) |
| Continuidad | RPO ≤24 h y RTO ≤8 h como metas candidatas sujetas a costo y restauración medida | No aprobadas ni demostradas; [preparación operativa](../ops/OPERATIONS_READINESS.md) |
| Rangos, cosméticos, pase y creadores | Proponer rangos visuales de apoyo, cosméticos, pase de temporada con recompensas cosméticas y rol visual para creadores colaboradores; permisos de staff separados | Dirección solicitada por el propietario; mecánica, beneficios, precio, duración, pagos y plugin pendientes; [propuesta de monetización](../product/MONETIZATION_AND_CREATOR_PROGRAM.md) |
| Política de beta pública | El propietario acepta probar acceso Java sin verificación oficial en un staging privado. La política de beta pública sigue sin decisión | Riesgo explícito por conflicto con las [Minecraft Usage Guidelines](https://www.minecraft.net/en-us/usage-guidelines), que describen acceso limitado a copias genuinas pagadas. La prueba no implica cumplimiento. Detalle: [opciones de acceso](../security/PLAYER_AUTHENTICATION_OPTIONS.md) |

Estas propuestas no sustituyen decisiones registradas como aceptadas. Las incertidumbres de tenancy, costos, privacidad, edad, backup, compatibilidad y política de acceso constituyen puertas de entrada de fase 4.

## ADRs individuales

- [ADR-001 — RPGCore como orquestador](ADR-001-rpgcore-orquestacion.md)
- [ADR-002 — Minecraft Java/Paper 26.1.2 (histórico; línea base reestablecida en ADR-006)](ADR-002-minecraft-26-1-2.md)
- [ADR-003 — Pipeline Bedrock sin costo para Scaffolding/Extension](ADR-003-pipeline-recursos-sin-costo.md)
- [ADR-004 — Línea base 26.3 (supersedido)](ADR-004-baseline-y-stack-esencial-26-3.md)
- [ADR-006 — Paper 26.1.2 para compatibilidad declarada de plugins](ADR-006-paper-26-1-2-plugin-compatibility.md)
- [ADR-005 — Staging con Docker Compose y puerta Always Free](ADR-005-staging-docker-compose.md)
