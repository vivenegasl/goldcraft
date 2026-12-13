# SAD — borrador inicial

**Estado:** Propuesta inicial, no aprobada como diseño técnico detallado. **Base:** brief maestro v0.2. **Fecha:** 2026-12-13.

## Propósito y alcance
Documentar una primera arquitectura mínima para una experiencia Survival RPG con Java y Bedrock. Este borrador no selecciona versiones ni demuestra compatibilidad, capacidad, costo o disponibilidad de servicios.

## Contexto de dominio
- **Jugador Java/Bedrock:** accede al mundo común y a la progresión compartida.
- **Operadores/moderadores:** administran acceso, permisos, protección y comunidad (flujos por especificar).
- **Proceso Paper:** autoridad inicial del juego y punto de integración de plugins.
- **Servicios externos/componentes:** autenticación/conversión Bedrock, persistencia propia PostgreSQL y proveedor de recursos; contratos y topología exactos pendientes.

Contextos candidatos, aún sin límites aprobados: mundo Survival/protección; progresión y personajes; economía/tiendas; contenido (misiones, NPC, criaturas, mazmorras); identidad/permisos; integración crossplay y recursos; operaciones/observabilidad. El [documento de dominio de fase 1](../product/DOMAIN_AND_MVP.md) desarrolla estos límites como hipótesis para revisión. RPGCore debe coordinar solo el dominio propio y adaptadores, evitando duplicar capacidades de plugins.

## C4 nivel 1 — contexto
```mermaid
flowchart LR
  Java[Jugador Java] --> Network[Minecraft Network LATAM]
  Bedrock[Jugador Bedrock] --> Network
  Staff[Operadores y moderadores] --> Network
  Network -. integración por validar .-> Mojang[Servicios de cuenta/protocolo]
  Network -. futuro .-> Community[Comunidad y canales externos]
```

## C4 nivel 2 — contenedores propuestos para inicio
```mermaid
flowchart LR
  J[Cliente Java] --> P[Proceso Paper único]
  B[Cliente Bedrock] --> G[Geyser + Floodgate, por validar]
  G --> P
  P --> X[Plugins de terceros, selección/compatibilidad por validar]
  P --> R[RPGCore, futuro]
  R --> DB[(PostgreSQL, cuando corresponda)]
  X --> Assets[Pipeline Nexo / Scaffolding / Rainbow, por validar]
```

La topología refleja la intención del brief; las flechas no son contratos implementados. No hay contenedor de despliegue construido.

## Contratos y responsabilidades por definir
- Autenticación Java/Bedrock, identidad canónica y asociación de UUID.
- APIs/eventos entre RPGCore y plugins; propiedad de datos y manejo de errores.
- Economía: operaciones atómicas, idempotencia, auditoría y prevención de duplicación.
- Persistencia: esquema, migraciones, retención, backups y recuperación.
- Recursos Bedrock: generación única de mappings, distribución y matriz de clientes.
- Operación: límites de confianza, puertos, permisos, logs y procedimientos de rollback.

## Restricciones y decisiones de partida del brief
OCI con Chile Central candidata; un solo proceso Paper al inicio; sin Velocity hasta necesidad demostrada; minijuegos completos pospuestos; no fijar versiones antes de verificar. Estas son premisas de planificación, no evidencia de funcionamiento.

## Validaciones requeridas antes del diseño de implementación
1. Revisar documentación oficial y compatibilidad de versiones exactas, licencias, dependencias y restricciones de cada plugin.
2. Probar clientes Java y Bedrock reales, incluyendo Android/iOS y UX táctil.
3. Medir carga, memoria, latencia y costos; verificar disponibilidad OCI/Always Free.
4. Definir modelo de identidad, datos, amenazas, economía y recuperación.
5. Refinar límites de dominio, diagramas de componentes, contratos y ADRs.

## Consecuencias conocidas
La topología mínima reduce complejidad operativa temprana, pero concentra fallos y carga en un proceso. La estrategia de migración y límites de capacidad siguen sin definir; no debe interpretarse como garantía de disponibilidad.
