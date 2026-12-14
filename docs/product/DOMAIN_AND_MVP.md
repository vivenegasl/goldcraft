# Dominio y alcance de lanzamiento — fase 1

**Estado:** aprobado como modelo de producto y planificación el 2026-12-13. No es especificación técnica ni aprobación de compatibilidad de plugins.
**Fuentes:** brief maestro v0.5 y Metamarco. El brief canónico permanece en `docs/PRODUCT_BRIEF.md`.

## Problema y resultado buscado

Un jugador de Chile debe poder entrar desde Java o Bedrock, comprender rápidamente cómo empezar, desarrollar un personaje en un Survival RPG persistente y encontrar motivos cooperativos y sociales para regresar. La experiencia requiere progresión y economía comprensibles, contenido inicial (misiones y una mazmorra) y operación segura. La network no debe exigir compras para avanzar ni vender poder competitivo.

Se conserva el alcance de lanzamiento descrito en el brief. El propietario aprobó el backlog MoSCoW y los umbrales candidatos como objetivos iniciales de evaluación beta; no son benchmarks, resultados medidos ni garantía de capacidad.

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
| RPGCore | Plugin propio, limitado a adaptar e integrar plugins existentes y orquestar sus flujos; no implementará reglas ni funciones de juego propias |

## Contextos candidatos y límites propuestos

Estos límites son hipótesis para descubrimiento; no equivalen a módulos de software aprobados.

| Contexto candidato | Responsabilidad que debe poseer | Integraciones candidatas / límite por resolver |
|---|---|---|
| Identidad y acceso | Identificar sesión, permisos y relación con progreso | Paper 26.3, Geyser/Floodgate y LuckPerms candidatos; no se ha probado el recorrido. ViaVersion solo si se decide aceptar clientes Java de otras versiones. No vincular cuentas por nombre visible. Política de cuenta canónica pendiente. |
| Mundo y protección | Construcción, interacción, supervivencia y protección de terrenos | Paper y GriefPrevention3D 19.3.0 candidato para claims personales/administrativas; declara rango que incluye 26.3 y licencia GPL. Es un fork comunitario; configuración y migración requieren revisión. |
| Personaje y progresión | Habilidades, desbloqueos y estado de personaje | RPGSkills es el candidato preferido para evaluación como sistema agrupado de habilidades, equipo, criaturas y raids. Es alternativa a AuraSkills + MythicMobs, no se sumará a ellos automáticamente. |
| Narrativa y misiones | NPC, objetivos, estados y recompensas de misión | RPGSkills anuncia misiones ligadas a NPC tras loot de estructuras, sin evidencia suficiente de autoría de cadenas Goldcraft. Citizens + BetonQuest son la alternativa candidata; el release de BetonQuest compatible con 26.3 sigue pendiente de resolver y probar. |
| Mazmorras y encuentros | Entrada, objetivos cooperativos, jefes y recompensa | Probar primero si raids/parties de RPGSkills cubren el primer contenido público. MythicDungeons se difiere mientras no se necesiten instancias; MythicMobs queda como alternativa si RPGSkills no cubre encuentros. |
| Economía e intercambio | Moneda, compra/venta y consistencia de transacciones | EssentialsX Core es único proveedor candidato del saldo; VaultUnlocked solo como API para recompensas de misiones si se requiere. QuickShop se difiere. Definir propiedad, idempotencia y auditoría. |
| Experiencia crossplay y recursos | Acceso Bedrock y presentación equivalente de UI/objetos | Geyser/Floodgate en Paper 26.3, sin ViaVersion por defecto. Comenzar con objetos vanilla; cualquier pack beta del candidato RPGSkills se prueba en Java/Bedrock. Alternativas gratuitas primero y desarrollo propio como último recurso. |
| Comunidad y eventos | Actividad social, eventos y convivencia | Parkour/actividad básica inicial; sistemas avanzados de grupos/gremios fuera del primer lanzamiento. |
| Operación y moderación | Permisos, respuesta a abuso, backups y salud del servicio | LuckPerms/spark/OCI son candidatos; controles, SLOs y responsabilidades por definir. |

## Flujo principal de lanzamiento

1. El jugador conecta desde un cliente compatible y recibe una entrada clara a la experiencia.
2. Completa orientación breve y llega a la primera zona de Survival.
3. Aprende el ciclo central de supervivencia, protección y progresión.
4. Recibe objetivos por misiones/NPC, desarrolla habilidades y usa la economía.
5. Participa en una actividad social y puede organizar una expedición a Ruinas Antiguas.
6. Conserva el progreso al salir y volver; las recompensas y transacciones no se duplican.

## Alcance aprobado

**En alcance del primer lanzamiento:** lobby/entrada, Survival RPG persistente, primera zona, habilidades, economía, NPC y misiones, primera mazmorra Ruinas Antiguas, actividad social básica, soporte Java/Bedrock y recuperación probada antes de beta/producción. Historias y prioridades están en [backlog MVP](../backlog/MVP.md).

**Fuera del lanzamiento inicial:** colección de minijuegos completos, múltiples regiones, Velocity y procesos separados sin necesidad demostrada, mazmorras privadas, gremios avanzados y expansión a México antes de validar Chile. Cosméticos/membresías se rigen por la política sin pay-to-win y no bloquean la progresión básica; el momento de venta requiere revisión comercial/legal posterior.

## Decisiones y asuntos pendientes

- **Aceptado por el propietario:** conservar el alcance de lanzamiento del brief y las prioridades MoSCoW del backlog.
- **Aceptado por el propietario:** usar los umbrales métricos propuestos como baseline inicial para evaluar la beta, sujeto a definición de muestra, clientes, privacidad y ventana operativa.
- **Aceptado por el propietario:** RPGCore solo coordina e integra plugins existentes; no se desarrollarán funciones de juego propias en él.
- **Aceptado por el propietario:** Scaffolding/Extension solo se considerarán sin costo; alternativas gratuitas primero y desarrollo propio como último recurso.
- **Aceptado por el propietario:** objetivo documental Paper 26.3/Java 25, conforme a [ADR-004](../adr/ADR-004-baseline-y-stack-esencial-26-3.md), sustituyendo la decisión histórica ADR-002. No implica compatibilidad integrada.
- **Preferencia del propietario:** evaluar RPGSkills como posible forma más entretenida y consolidada de agrupar varias funciones; no equivale aún a selección de producción.
- **Pendiente de definición:** identidad canónica y vinculación Java/Bedrock; qué progreso es compartido a nivel de cuenta/personaje; propiedad de moneda y recompensas; método de party; reglas de muerte/reintento/abandono de mazmorra; reglas de protección y permisos; alcance exacto de la actividad social.
- **Pendiente técnico:** versión exacta, licencias y compatibilidad de los candidatos del [stack esencial](../architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md); capacidad y pipeline de recursos. No se han instalado ni probado plugins.
