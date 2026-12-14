# SAD — arquitectura inicial

**Estado:** borrador documental. Refleja el dominio aprobado y elecciones tecnológicas candidatas; no es diseño de implementación ni prueba de compatibilidad. **Base:** brief maestro v0.3 y [investigación documental](PLUGIN_COMPATIBILITY_2026-12-13.md). **Fecha:** 2026-12-13.

## Propósito y alcance

Describir límites y dependencias candidatos para una experiencia Survival RPG compartida por Java y Bedrock. La línea base aprobada para investigar es Minecraft Java/Paper 26.3; el candidato publicado consultado era Paper Build #277, con Java 25. No se instaló servidor ni se probó ningún artefacto.

## Contexto de dominio

- **Jugador Java/Bedrock:** accede al mundo común; identidad y progreso compartido requieren diseño.
- **Operadores/moderadores:** controlan permisos, protección, soporte, recuperación y convivencia.
- **Proceso Paper:** autoridad inicial para mundo y plugins en un único proceso, sujeto a prueba.
- **Plugins de terceros:** propietarios de las capacidades que cada uno provea. Sus datos y dependencias deben identificarse por componente.
- **RPGCore:** futuro adaptador/orquestador entre plugins, sin almacenamiento de dominio ni funciones propias de juego, conforme a [ADR-001](../adr/ADR-001-rpgcore-orquestacion.md).
- **Persistencia:** solo la que exijan los plugins aprobados. PostgreSQL figura en el brief, pero no se selecciona como base de RPGCore ni como servicio necesario hasta conocer datos y requisitos reales.

Los contextos y responsabilidades de producto son candidatos del [documento de dominio](../product/DOMAIN_AND_MVP.md). La [matriz de plugins](PLUGIN_COMPATIBILITY_2026-12-13.md) distingue soporte declarado, builds de desarrollo y puntos sin evidencia estable.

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
  J[Cliente Java] --> P[Paper 26.3 candidato]
  B[Cliente Bedrock] --> G[Geyser + Floodgate, por validar]
  G --> P
  P --> X[Plugins existentes, candidatos]
  P --> R[RPGCore, adaptadores futuros]
  R -. APIs/eventos .-> X
  X --> Data[(Almacenamiento que requieran los plugins, por identificar)]
  Asset[Autor de recursos] --> Rainbow[Rainbow + flujo manual, alternativa gratuita]
  Rainbow --> Packs[Pack Bedrock y mappings]
  Packs -. despliegue futuro .-> G
```

Las flechas son relaciones candidatas, no contratos implementados. Rainbow es una herramienta de autoría cliente y el diagrama no implica instalarla ahora. Scaffolding de pago queda fuera del flujo conforme a [ADR-003](../adr/ADR-003-pipeline-recursos-sin-costo.md).

## Límites de responsabilidad

| Elemento | Responsabilidad candidata | Límite actual |
|---|---|---|
| Paper | Mundo y API Bukkit/Paper | Build exacto sujeto a reconsulta y prueba en fase 4 |
| Geyser/Floodgate | Traducción de protocolo y acceso Bedrock según configuración | Identidad, autenticación y conexión real no probadas |
| Plugins seleccionados | Funciones de permisos, habilidades, NPC, misiones, economía, protección y mazmorra | Matriz documental no valida combinaciones ni integridad de transacciones |
| RPGCore | Adaptadores y coordinación de APIs/eventos ya existentes | Sin sistemas, estado de personaje, lógica de dominio o mecánicas propias |
| Recursos Bedrock | Generar/ajustar packs y mappings para contenido aprobado | Rainbow es experimental; la equivalencia se debe comprobar en clientes reales |
| Persistencia | Datos de plugins elegidos y respaldos correspondientes | Motor y esquema no fijados; no asumir que se necesita PostgreSQL |

## Contratos por definir antes de implementación

- Autenticación Java/Bedrock, identidad canónica y asociación segura de UUID.
- Qué plugin es dueño de cada dato y API; orden de integración, errores, idempotencia y comportamiento cuando un plugin no está disponible.
- Economía: fuente de verdad del balance, atomicidad de pago/objeto, auditoría, recuperación y prevención de duplicación.
- Misión y mazmorra: persistencia de estado, party, desconexión/reintento y entrega de recompensa.
- Recurso Bedrock: fuente del pack Java, cobertura de conversión, mappings, distribución y dispositivos admitidos.
- Operación: puertos/UDP para Bedrock, mínimo privilegio, límites de confianza, secretos, logs, backups y rollback.

## Decisiones de partida y hallazgos

- Java/Paper 26.3 y Java 25 son la línea base documental aprobada; no una combinación probada.
- Paper incluye spark desde 1.21, así que el perfilador independiente no se añade al baseline salvo necesidad.
- Se encontró candidato estable para AuraSkills, MythicMobs, MythicDungeons, VaultUnlocked y varios componentes más; BetonQuest y EssentialsX solo declaran 26.3 en build de desarrollo.
- GriefPrevention upstream no declara 26.3; existe un fork con rango que lo incluye, pero añade riesgo de continuidad/migración.
- El flujo de recursos sin costo tiene Rainbow y tareas manuales; no es cobertura equivalente comprobada para Scaffolding.
- El resultado línea por línea está en la [matriz documental](PLUGIN_COMPATIBILITY_2026-12-13.md).

## Validación pendiente

1. En fase 3: cerrar identidad, propiedad de datos, amenazas, privacidad, costos, recuperación y condiciones de staging.
2. En fase 4, en staging OCI aislado: fijar hashes; instalar Paper y solo plugins aprobados; verificar compatibilidad mutua, APIs, clientes Java/Bedrock y recursos.
3. Medir TPS/MSPT, estabilidad, concurrencia y latencia con la carga acordada; probar integridad de recompensas y restauración; registrar ambiente y resultados.

La estrategia de migración y límites de capacidad siguen sin validar. Esta propuesta no garantiza disponibilidad ni capacidad OCI.
