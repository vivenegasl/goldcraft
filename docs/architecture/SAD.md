# SAD — arquitectura inicial

**Estado:** borrador documental. Refleja el dominio aprobado y elecciones tecnológicas candidatas; no es diseño de implementación ni prueba de compatibilidad. **Base:** brief maestro v0.5, [ADR-004](../adr/ADR-004-baseline-y-stack-esencial-26-3.md) y [stack esencial](ESSENTIAL_PLUGIN_STACK_2026-12-14.md). **Fecha:** 2026-12-14.

## Propósito y alcance

Describir límites y dependencias candidatos para una experiencia Survival RPG compartida por Java y Bedrock. La línea base documental es Minecraft Java/Paper 26.3 y Java 25; Paper Build 277 estable se consultó el 2026-12-14. El artefacto no se fijó ni se instaló y ningún plugin se probó.

## Contexto de dominio

- **Jugador Java/Bedrock:** accede al mundo común; identidad y progreso compartido requieren diseño.
- **Operadores/moderadores:** controlan permisos, protección, soporte, recuperación y convivencia.
- **Proceso Paper:** autoridad inicial para mundo y plugins en un único proceso, sujeto a prueba.
- **Plugins de terceros:** propietarios de las capacidades que cada uno provea. Sus datos y dependencias deben identificarse por componente.
- **RPGCore:** futuro adaptador/orquestador entre plugins, sin almacenamiento de dominio ni funciones propias de juego, conforme a [ADR-001](../adr/ADR-001-rpgcore-orquestacion.md).
- **Persistencia:** solo la que exijan los plugins aprobados. PostgreSQL figura en el brief, pero no se selecciona como base de RPGCore ni como servicio necesario hasta conocer datos y requisitos reales.

Los contextos y responsabilidades de producto son candidatos del [documento de dominio](../product/DOMAIN_AND_MVP.md). El [stack esencial](ESSENTIAL_PLUGIN_STACK_2026-12-14.md) es la recomendación vigente; la [matriz anterior](PLUGIN_COMPATIBILITY_2026-12-13.md) conserva la consulta histórica de 26.1.2.

## C4 nivel 1 — contexto

```mermaid
flowchart LR
  Java[Jugador Java] --> Network[Minecraft Network LATAM]
  Bedrock[Jugador Bedrock] --> Network
  Staff[Operadores y moderadores] --> Network
  Network -. integración por validar .-> Mojang[Servicios de cuenta/protocolo]
  Network -. futuro .-> Community[Comunidad y canales externos]
```

## C4 nivel 2 — contenedores propuestos

```mermaid
flowchart LR
  J[Cliente Java 26.3] --> P[Paper 26.3 candidato]
  B[Cliente Bedrock] --> G[Geyser + Floodgate; emula Java 26.3]
  G --> P
  P --> X[Plugins existentes, candidatos]
  P --> R[RPGCore, adaptadores futuros]
  R -. APIs/eventos .-> X
  X --> Data[(Almacenamiento que requieran los plugins, por identificar)]
  Asset[Autor de recursos] -. pack opcional .-> Packs[Pack del proveedor o recursos vanilla]
  Packs -. distribución por validar .-> G
```

Las flechas son relaciones candidatas, no contratos implementados. Con Paper 26.3, la ruta Bedrock de Geyser no necesita ViaVersion; la conexión real sigue sin probar. RPGSkills es un candidato preferido, no instalado; su pack beta se debe revisar en ambos tipos de cliente. Scaffolding de pago queda fuera del flujo conforme a [ADR-003](../adr/ADR-003-pipeline-recursos-sin-costo.md). Las fronteras de confianza y controles propuestos se desarrollan en el [modelo de amenazas](../security/THREAT_MODEL.md) y los [documentos de operación](../ops/OPERATIONS_READINESS.md).

## Límites de responsabilidad

| Elemento | Responsabilidad candidata | Límite actual |
|---|---|---|
| Paper | Mundo y API Bukkit/Paper 26.3 | Build 277 estable consultada; artefacto, hash y configuración sujetos a fijación en fase 4 |
| Geyser/Floodgate | Traducción de protocolo Bedrock e identidad | Emula Java 26.3; versión exacta, identidad, autenticación y conexión real no probadas; ViaVersion no se requiere por defecto |
| Plugins seleccionados | Funciones de permisos, habilidades, NPC, misiones, economía y protección | [Stack esencial](ESSENTIAL_PLUGIN_STACK_2026-12-14.md) documenta candidatos; no valida combinación ni integridad |
| RPGCore | Adaptadores y coordinación de APIs/eventos ya existentes | Sin sistemas, estado de personaje, lógica de dominio o mecánicas propias |
| Recursos Bedrock | Entregar pack opcional del plugin elegido o usar recursos vanilla | El pack de RPGSkills es beta; entrega/equivalencia se deben comprobar en clientes reales. No hay conversor aprobado |
| Persistencia | Datos de plugins elegidos y respaldos correspondientes | Motor y esquema no fijados; no asumir que se necesita PostgreSQL |

## Contratos por definir antes de implementación

- Autenticación Java/Bedrock, identidad canónica y asociación segura de UUID.
- Qué plugin es dueño de cada dato y API; orden de integración, errores, idempotencia y comportamiento cuando un plugin no está disponible.
- Economía: fuente de verdad del balance, atomicidad de pago/objeto, auditoría, recuperación y prevención de duplicación.
- Misión y mazmorra: persistencia de estado, party, desconexión/reintento y entrega de recompensa.
- Recurso Bedrock: fuente del pack Java, cobertura de conversión, mappings, distribución y dispositivos admitidos.
- Operación: puertos/UDP para Bedrock, mínimo privilegio, límites de confianza, secretos, logs, backups y rollback.

## Decisiones de partida y hallazgos

- Paper 26.3 y Java 25 son la línea base documental conforme a ADR-004; no una combinación probada.
- Paper incluye spark desde 1.21, así que el perfilador independiente no se añade al baseline salvo necesidad.
- EssentialsX declara 26.3 soportado con prioridad baja; BetonQuest estable 3.2.0 no declara 26.3, aunque hay un build DEV con rango que lo incluye.
- RPGSkills 1.0.24 declara un JAR 26.3 y agrupa varias capacidades, pero tiene código privado, licencia ARR, baja adopción y pack beta; se comparará con AuraSkills + MythicMobs, no se apilarán ambos.
- GriefPrevention3D 19.3.0 declara un rango Paper/Bukkit que incluye 26.3 y GPL; es un fork que requiere revisión de procedencia, persistencia y migración. SimpleGroupsAndClaims 2.0 no se selecciona porque su licencia no está especificada.
- Geyser emula Java 26.3, así que Paper 26.3 elimina la necesidad documental de ViaVersion para Bedrock; la integración sigue pendiente de pruebas.
- El [stack esencial](ESSENTIAL_PLUGIN_STACK_2026-12-14.md) contiene el análisis vigente; la [matriz previa](PLUGIN_COMPATIBILITY_2026-12-13.md) es histórica.

## Validación pendiente

1. Fase 3 dejó diseños documentales en el [modelo de amenazas](../security/THREAT_MODEL.md), [inventario de privacidad](../security/DATA_AND_PRIVACY.md), [preparación operativa](../ops/OPERATIONS_READINESS.md) y [plan OCI](../ops/OCI_STAGING_PLAN.md). Identidad, dueño de balance, privacidad/edad, costos, cuotas, retención y RPO/RTO aún requieren aprobación o validación.
2. En fase 4, únicamente después de superar sus puertas: preparar staging OCI aislado, fijar hashes; instalar Paper y solo plugins aprobados; verificar compatibilidad mutua, APIs, clientes Java/Bedrock y recursos.
3. Medir TPS/MSPT, estabilidad, concurrencia y latencia con la carga acordada; probar integridad de recompensas y restauración; registrar ambiente y resultados. No se han ejecutado estas pruebas.

La estrategia de migración y límites de capacidad siguen sin validar. Esta propuesta no garantiza disponibilidad ni capacidad OCI.
