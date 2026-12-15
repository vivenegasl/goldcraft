# SAD — arquitectura inicial

**Estado:** arquitectura inicial y topología del staging seleccionada. Paper arrancó localmente en ambos perfiles; RPGSkills presentó errores y Citizens + BetonQuest no se probaron en misiones. El digest ARM64 está bloqueado por hallazgos críticos Trivy. OCI y clientes de juego no se probaron. **Base:** brief maestro, [ADR-006](../adr/ADR-006-paper-26-1-2-plugin-compatibility.md), [ADR-005](../adr/ADR-005-staging-docker-compose.md) y [stack esencial](ESSENTIAL_PLUGIN_STACK_2026-12-15.md). Ver [informe local](../ops/LOCAL_STAGING_VALIDATION_2026-12-15.md). **Fecha:** 2026-12-15.

## Propósito y alcance

Describir límites y dependencias para una experiencia Survival RPG compartida por Java y Bedrock. La línea base vigente es Minecraft Java/Paper 26.1.2 y Java 25. Paper build 74 está fijado por SHA-256 y la imagen de contenedor por digest; ambos tienen artefactos ARM64. Paper alcanzó `Done` localmente en los dos perfiles. RPGSkills produjo errores; Citizens + BetonQuest cargaron sin prueba funcional de misiones. Trivy halló vulnerabilidades críticas en el digest ARM64, así que no se despliega. La VM OCI sigue pendiente.

## Contexto de dominio

- **Jugador Java/Bedrock:** accede al mundo común; identidad y progreso compartido requieren diseño.
- **Operadores/moderadores:** controlan permisos, protección, soporte, recuperación y convivencia.
- **Contenedor de staging:** un proceso Paper bajo Docker Compose en una VM Ubuntu 24.04 ARM64, si la tenancy supera la puerta Always Free; Minecraft corre sin root.
- **Persistencia:** volumen Docker nombrado en `/data` para mundo, configuraciones y datos de plugins. Los JARs llegan en un montaje de solo lectura y no se guardan en Git.
- **Plugins de terceros:** propietarios de las capacidades que cada uno provea. Sus datos y dependencias deben identificarse por componente.
- **RPGCore:** futuro adaptador/orquestador entre plugins, sin almacenamiento de dominio ni funciones propias de juego, conforme a [ADR-001](../adr/ADR-001-rpgcore-orquestacion.md).
- **Persistencia:** solo la que exijan los plugins aprobados. PostgreSQL figura en el brief, pero no se selecciona como base de RPGCore ni como servicio necesario hasta conocer datos y requisitos reales.

Los contextos y responsabilidades de producto son candidatos del [documento de dominio](../product/DOMAIN_AND_MVP.md). El [stack esencial](ESSENTIAL_PLUGIN_STACK_2026-12-15.md) es la recomendación vigente; [ADR-004](../adr/ADR-004-baseline-y-stack-esencial-26-3.md) y la matriz del 2026-12-13 conservan decisiones y consultas anteriores.

## C4 nivel 1 — contexto

```mermaid
flowchart LR
  Java[Jugador Java] --> Network[Minecraft Network LATAM]
  Bedrock[Jugador Bedrock] --> Network
  Staff[Operadores y moderadores] --> Network
  Network -. integración por validar .-> Mojang[Servicios de cuenta/protocolo]
  Network -. futuro .-> Community[Comunidad y canales externos]
```

## C4 nivel 2 — topología de staging preparada

```mermaid
flowchart LR
  J[Cliente Java 26.3 que traduce Geyser] -->|TCP 25565| Host[VM Ubuntu 24.04 ARM64 en OCI]
  B[Cliente Bedrock] -->|TCP/UDP 19132| Host
  Admin[Administrador] -->|SSH restringido| Host
  Host --> Engine[Docker Engine + Compose]
  Engine --> P[Contenedor itzg · Java 25 · Paper 26.1.2 build 74]
  Artifacts[Paper y JARs fijados por hash] -->|montaje de solo lectura| P
  P --> Data[(Volumen persistente /data)]
  P --> G[Geyser + Floodgate]
  Admin -. RCON desactivado .-> P
  P --> X[Plugins existentes, candidatos]
  P --> R[RPGCore, adaptadores futuros]
  R -. APIs/eventos .-> X
  X --> Data[(Almacenamiento que requieran los plugins, por identificar)]
  Asset[Autor de recursos] -. pack opcional .-> Packs[Pack del proveedor o recursos vanilla]
  Packs -. distribución por validar .-> G
```

El diagrama describe configuración versionada, no infraestructura activa. La VCN y el host limitarán el origen a testers. RCON queda apagado. AuthMe usa `online-mode=false` solo para el staging privado solicitado; el riesgo de suplantación y el conflicto con reglas de Minecraft siguen explícitos. Geyser emula Java 26.3; ViaVersion traduce al backend Paper 26.1.2. Los perfiles Compose mantienen RPGSkills y Citizens+BetonQuest en volúmenes separados. La conexión real sigue pendiente. Ver [modelo de amenazas](../security/THREAT_MODEL.md) y [runbook](../ops/OCI_STAGING_PLAN.md).

## Límites de responsabilidad

| Elemento | Responsabilidad candidata | Límite actual |
|---|---|---|
| Docker Compose / imagen itzg | Ejecutar un proceso Paper con límites y persistencia | Compose listo; digest multi-arquitectura fijado; OCI bloqueado por precomprobación Always Free |
| Paper | Mundo y API Bukkit/Paper 26.1.2 | Build 74 fijada por SHA-256; arranque local confirmado. Digest ARM64 bloqueado por críticos Trivy; no hay OCI |
| Geyser/Floodgate/ViaVersion | Puente de protocolo Bedrock e identidad | Geyser y ViaVersion cargaron localmente; Geyser emula Java 26.3 y ViaVersion se necesita hacia Paper 26.1.2. Identidad, AuthMe y clientes reales aún no probados |
| Plugins seleccionados | Funciones de permisos, habilidades, NPC, misiones, economía y protección | [Stack esencial](ESSENTIAL_PLUGIN_STACK_2026-12-15.md) documenta candidatos; no valida combinación ni integridad |
| RPGCore | Adaptadores y coordinación de APIs/eventos ya existentes | Sin sistemas, estado de personaje, lógica de dominio o mecánicas propias |
| Recursos Bedrock | Entregar pack opcional del plugin elegido o usar recursos vanilla | El pack de RPGSkills es beta; entrega/equivalencia se deben comprobar en clientes reales. No hay conversor aprobado |
| Persistencia | Volumen Docker en `/data` con mundo, configuración y datos de plugins | Copia/restauración no ensayada; no hay base de datos separada ni necesidad asumida de PostgreSQL |

## Contratos por definir antes de implementación

- Autenticación Java/Bedrock, identidad canónica y asociación segura de UUID.
- Qué plugin es dueño de cada dato y API; orden de integración, errores, idempotencia y comportamiento cuando un plugin no está disponible.
- Economía: fuente de verdad del balance, atomicidad de pago/objeto, auditoría, recuperación y prevención de duplicación.
- Misión y mazmorra: persistencia de estado, party, desconexión/reintento y entrega de recompensa.
- Recurso Bedrock: fuente del pack Java, cobertura de conversión, mappings, distribución y dispositivos admitidos.
- Operación: puertos/UDP para Bedrock, mínimo privilegio, límites de confianza, secretos, logs, backups y rollback.

## Decisiones de partida y hallazgos

- Paper 26.1.2 y Java 25 son la línea base vigente conforme a ADR-006; la combinación con plugins aún no está probada.
- Paper incluye spark desde 1.21, así que el perfilador independiente no se añade al baseline salvo necesidad.
- EssentialsX 2.22.0 y BetonQuest 3.2.0 declaran 26.1.2; Paper build 74 es de julio de 2026 y debe revisarse antes de beta.
- RPGSkills 1.0.20 declara un JAR 26.1.2 y agrupa varias capacidades, pero tiene código privado, licencia ARR, baja adopción y pack beta; se comparará con AuraSkills + MythicMobs, no se apilarán ambos.
- GriefPrevention3D 19.3.2 declara un rango Paper/Bukkit que incluye 26.1.2 y GPL; es un fork que requiere revisión de procedencia, persistencia y migración. SimpleGroupsAndClaims 2.0 no se selecciona porque su licencia no está especificada.
- Geyser emula Java 26.3; Paper 26.1.2 requiere ViaVersion según su guía. La integración sigue pendiente de pruebas.
- El [stack esencial](ESSENTIAL_PLUGIN_STACK_2026-12-15.md) contiene el análisis vigente; la revisión de plugins de referencia y ADR-004 son históricos.

## Validación pendiente

La evidencia de pruebas, el bloqueo de RPGSkills y los hallazgos Trivy están en el [informe local de fase 4](../ops/LOCAL_STAGING_VALIDATION_2026-12-15.md). El diseño no implica que la imagen sea segura para desplegar, ni que los plugins tengan compatibilidad funcional.

1. Fase 3 dejó diseños documentales en el [modelo de amenazas](../security/THREAT_MODEL.md), [inventario de privacidad](../security/DATA_AND_PRIVACY.md), [preparación operativa](../ops/OPERATIONS_READINESS.md) y [plan OCI](../ops/OCI_STAGING_PLAN.md). Identidad, dueño de balance, privacidad/edad, costos, cuotas, retención y RPO/RTO aún requieren aprobación o validación.
2. En fase 4, únicamente después de superar sus puertas: preparar staging OCI aislado, fijar hashes; instalar Paper y solo plugins aprobados; verificar compatibilidad mutua, APIs, clientes Java/Bedrock y recursos.
3. Medir TPS/MSPT, estabilidad, concurrencia y latencia con la carga acordada; probar integridad de recompensas y restauración; registrar ambiente y resultados. No se han ejecutado estas pruebas.

La estrategia de migración y límites de capacidad siguen sin validar. Esta propuesta no garantiza disponibilidad ni capacidad OCI.
