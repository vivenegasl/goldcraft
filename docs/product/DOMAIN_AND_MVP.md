# Dominio y alcance de lanzamiento — borrador de fase 1

**Estado:** propuesta para revisión del propietario. No es especificación técnica ni aprobación de plugins.
**Fuentes:** brief maestro v0.2 y Metamarco. El brief se conserva en `docs/PRODUCT_BRIEF.md`.

## Problema y resultado buscado

Un jugador de Chile debe poder entrar desde Java o Bedrock, comprender rápidamente cómo empezar, desarrollar un personaje en un Survival RPG persistente y encontrar motivos cooperativos y sociales para regresar. La experiencia requiere progresión y economía comprensibles, contenido inicial (misiones y una mazmorra) y operación segura. La network no debe exigir compras para avanzar ni vender poder competitivo.

El alcance de lanzamiento se preserva conforme al brief. El orden MoSCoW del backlog es una propuesta inicial: se debe aprobar antes de tratarlo como compromiso.

## Actores

| Actor | Necesidad / resultado |
|---|---|
| Jugador nuevo Java | Conectar, orientarse y comenzar Survival sin conocimiento previo del servidor |
| Jugador nuevo Bedrock (Windows/móvil) | Completar los mismos recorridos importantes con controles e interfaz utilizables |
| Jugador recurrente | Retomar mundo, personaje, misiones y economía con progreso consistente |
| Grupo de 1–4 jugadores | Preparar y completar la primera mazmorra cooperativa |
| Moderador | Aplicar controles de seguridad y convivencia con permisos mínimos y trazabilidad |
| Operador | Mantener servicio, respaldos y estado operativo observables; capacidad aún no determinada |
| Diseñador de contenido | Configurar zonas, NPC, misiones y encuentros mediante componentes con responsabilidades claras |

## Glosario ubicuo inicial

| Término | Significado en el proyecto |
|---|---|
| Jugador | Persona que usa un cliente Minecraft para acceder a la network |
| Identidad de jugador | Identificador lógico que vincula acceso y progreso; política de vinculación Java/Bedrock pendiente |
| Personaje | Estado de juego persistente asociado a una identidad según reglas por definir |
| Survival RPG | Modalidad central que combina supervivencia, construcción y progresión RPG |
| Progresión | Cambios persistentes de habilidades, desbloqueos y avance del personaje |
| Zona | Área del mundo con propósito y contenido definidos |
| Misión | Objetivos narrativos o de actividad con estados y recompensas definidos |
| Mazmorra | Experiencia cooperativa estructurada con encuentros, acertijos, jefe y recompensas |
| Economía | Reglas para obtener, transferir y gastar moneda/objetos; integridad transaccional pendiente de diseño |
| Crossplay | Participación de clientes Java y Bedrock en el mismo mundo y experiencia compartida |
| Plugin de terceros | Componente externo que aporta capacidades; su compatibilidad y responsabilidad deben verificarse |
| RPGCore | Plugin propio propuesto para reglas de dominio e integración que no cubran los componentes adoptados |

## Contextos candidatos y límites propuestos

Estos límites son hipótesis para descubrimiento; no equivalen a módulos de software aprobados.

| Contexto candidato | Responsabilidad que debe poseer | Integraciones candidatas / límite por resolver |
|---|---|---|
| Identidad y acceso | Identificar sesión, permisos y relación con progreso | Paper, Geyser/Floodgate y LuckPerms candidatos. No vincular cuentas por nombre visible. Política de cuenta canónica pendiente. |
| Mundo y protección | Construcción, interacción, supervivencia y protección de terrenos | Paper y GriefPrevention candidatos. Definir autoridad sobre estado de mundo y límites de protección. |
| Personaje y progresión | Habilidades, desbloqueos y estado de personaje | AuraSkills para habilidades; RPGCore para reglas propias. Evitar duplicar XP/habilidades. |
| Narrativa y misiones | NPC, objetivos, estados y recompensas de misión | Citizens/BetonQuest candidatos; contrato de recompensa con progresión/economía pendiente. |
| Mazmorras y encuentros | Entrada, objetivos cooperativos, jefes y recompensa | MythicMobs y componentes Paper candidatos; gestión de party/instancias aún no decidida. |
| Economía e intercambio | Moneda, compra/venta y consistencia de transacciones | EssentialsX, VaultUnlocked y QuickShop-Hikari candidatos; definir dueño de balance, idempotencia y auditoría. |
| Experiencia crossplay y recursos | Acceso Bedrock y presentación equivalente de UI/objetos | Geyser/Floodgate, Nexo, Scaffolding/Extension y Geyser Rainbow nombrados en el brief; compatibilidad y pipeline sin validar. |
| Comunidad y eventos | Actividad social, eventos y convivencia | Parkour/actividad básica inicial; sistemas avanzados de grupos/gremios fuera del primer lanzamiento. |
| Operación y moderación | Permisos, respuesta a abuso, backups y salud del servicio | LuckPerms/spark/OCI son candidatos; controles, SLOs y responsabilidades por definir. |

## Flujo principal de lanzamiento

1. El jugador conecta desde un cliente compatible y recibe una entrada clara a la experiencia.
2. Completa orientación breve y llega a la primera zona de Survival.
3. Aprende el ciclo central de supervivencia, protección y progresión.
4. Recibe objetivos por misiones/NPC, desarrolla habilidades y usa la economía.
5. Participa en una actividad social y puede organizar una expedición a Ruinas Antiguas.
6. Conserva el progreso al salir y volver; las recompensas y transacciones no se duplican.

## Alcance propuesto

**En alcance del primer lanzamiento:** lobby/entrada, Survival RPG persistente, primera zona, habilidades, economía, NPC y misiones, primera mazmorra Ruinas Antiguas, actividad social básica, soporte Java/Bedrock y recuperación probada antes de beta/producción. Historias y prioridades están en [backlog MVP](../backlog/MVP.md).

**Fuera del lanzamiento inicial:** colección de minijuegos completos, múltiples regiones, Velocity y procesos separados sin necesidad demostrada, mazmorras privadas, gremios avanzados y expansión a México antes de validar Chile. Cosméticos/membresías se rigen por la política sin pay-to-win y no bloquean la progresión básica; el momento de venta requiere revisión comercial/legal posterior.

## Decisiones y asuntos pendientes

- **Aceptado por el propietario:** conservar todo el alcance de lanzamiento del brief y priorizarlo con MoSCoW; métricas y umbrales se proponen para revisión.
- **Propuesta:** las prioridades del backlog de esta fase se mantienen como borrador hasta aprobación.
- **Pendiente de definición:** identidad canónica y vinculación Java/Bedrock; qué progreso es compartido a nivel de cuenta/personaje; propiedad de moneda y recompensas; método de party; reglas de muerte/reintento/abandono de mazmorra; reglas de protección y permisos; alcance exacto de la actividad social.
- **Pendiente técnico:** versiones, licencias, compatibilidad, capacidad y pipeline de recursos, a investigar en fases posteriores.
