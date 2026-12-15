**Histórico:** esta recomendación 26.3 quedó sustituida el 2026-12-15 por [ADR-006](../adr/ADR-006-paper-26-1-2-plugin-compatibility.md). La versión vigente del stack está en [ESSENTIAL_PLUGIN_STACK_2026-12-15.md](ESSENTIAL_PLUGIN_STACK_2026-12-15.md).

# Stack esencial de plugins — Goldcraft 26.3

**Revisado:** 2026-12-15. **Estado:** selección fijada para evaluación de fase 4; artefactos, hashes y Compose preparados, pero no desplegados en OCI ni probados integrados. El alcance de producto no cambia. La definición de "esencial" es el menor conjunto de responsabilidades que cubre el lanzamiento, no una aprobación ciega de cada JAR.

## Línea base

- Minecraft Java/Paper **26.3**, Paper Build **277 estable**, con **Java 25**. JAR y SHA-256 fijados en [manifiesto de staging](../../deploy/oci/staging/plugins.manifest.json); imagen Docker fijada por digest.
- Geyser emula un cliente Java 26.3. En un backend Paper 26.3 no hace falta ViaVersion para Bedrock; añadirlo solo si Goldcraft decide admitir clientes Java de otras versiones. [Paper](https://papermc.io/downloads/paper) · [requisito Java de Paper](https://docs.papermc.io/paper/getting-started/) · [versiones de Geyser](https://geysermc.org/wiki/geyser/supported-versions/).
- Compatibilidad declarada por un proveedor no demuestra que el artefacto arranque ni que el conjunto funcione integrado.

## Conjunto mínimo recomendado para validar

| Responsabilidad | Candidato | Decisión y límite |
|---|---|---|
| Motor/ejecución | Paper 26.3 build 277 + Java 25 en `itzg/minecraft-server:java25` | Artefactos por hash/digest y Compose fijados; arranque en OCI aún bloqueado por la verificación Always Free. Proceso Minecraft no-root y `/data` persistente. |
| Crossplay Bedrock | Geyser-Spigot 2.12.2 build 1337 + Floodgate 2.2.5 build 141 | JARs y hashes fijados. Bedrock autenticado entra sin Java; compatibilidad, configuración y recorrido real siguen pendientes. |
| Grupos y permisos | LuckPerms | Candidato para grupos de apoyo, creadores y staff con permisos separados; no cobra, no es tienda y no crea cosméticos ni pases. |
| Comandos, economía y comercio básico | EssentialsX 2.22.0 Core | JAR/hash fijados, pero el artefacto Modrinth consultado declara hasta 26.1.2; 26.3 es una prueba experimental, no soporte confirmado. Será el único dueño candidato del saldo. No sumar EssentialsXChat. [Soporte](https://essentialsx.net/downloads) · [economía/signos](https://github.com/EssentialsX/Essentials/wiki/Home). |
| Habilidades, equipo, criaturas y raids | **RPGSkills 1.0.24 como candidato preferido para evaluar primero** | Su publicación lista un JAR específico para 26.3 y agrupa clases/habilidades, equipo, criaturas, raids, grupos y misiones ligadas a NPC tras encontrar botín de estructuras. Evaluarlo como reemplazo de AuraSkills + MythicMobs, nunca apilado con ambos sin una carencia probada. El código es privado, la licencia publicada es ARR, la adopción pública es pequeña y el pack de recursos figura beta; sus misiones no acreditan todavía autoría de las cadenas narrativas Goldcraft. [Versión 26.3](https://modrinth.com/plugin/rpgskills/version/1.0.24) · [funciones](https://chw3021.github.io/rpgskills-site/features/) · [soporte y pack](https://chw3021.github.io/rpgskills-site/support/) · [licencia/publicación](https://modrinth.com/plugin/rpgskills). |
| NPC y misiones configurables | RPGSkills en el perfil principal; Citizens 2.0.44 build 4275 + BetonQuest 3.4.0-DEV-47 en perfil aislado | El JAR de Citizens se compiló para 26.3. Hangar declara que BetonQuest DEV-47 soporta 26.1.2 y 26.4+, **no 26.3**; se incluye solo para intentar una evaluación controlada y se detiene si no carga. No usar en beta/producción. No activar dos dueños de misiones/recompensas a la vez. [Citizens build 4275](https://ci.citizensnpcs.co/job/Citizens2/4275/net.citizensnpcs%24citizens-v26_3_R1/) · [BetonQuest DEV-47](https://hangar.papermc.io/BetonQuest/BetonQuest/versions/3.4.0-DEV-47). |
| Protección de parcelas | GriefPrevention3D 19.3.2 | Hangar declara Bukkit/Paper 1.8.8–26.4 y licencia GPL; permite claims personales y administrativos. Es un fork comunitario; revisar configuración, permisos y persistencia. [Versión 19.3.2](https://hangar.papermc.io/castledking/GriefPrevention3D/versions/19.3.2). |
| Puente de economía | VaultUnlocked, condicional | Solo si el plugin de misiones seleccionado entrega/consulta dinero por Vault. No posee el saldo. No instalar el Vault clásico junto a VaultUnlocked. [Versiones](https://modrinth.com/plugin/vaultunlocked/versions). |

**RPGSkills es la primera opción a probar**, atendiendo a la preferencia del propietario y a la reducción de plugins. Si falla una capacidad o el recorrido Bedrock, volver al par AuraSkills + MythicMobs para esas responsabilidades, sin ejecutar ambos diseños en paralelo. Para la narrativa de misiones, exigir una demostración de que el contenido puede configurarse; si no, mantener la ruta Citizens + BetonQuest o seleccionar otro plugin existente.

## Diferidos o fuera del conjunto esencial

| Plugin / función | Tratamiento |
|---|---|
| AuraSkills + MythicMobs | Alternativa de respaldo a RPGSkills; no se suman automáticamente. MythicMobs puede ser preferible si se necesitan encuentros y fases de jefe hechos a medida que RPGSkills no cubra. |
| SimpleGroupsAndClaims 2.0 | No seleccionarlo aún: aunque declara Paper 26.3 y combina claims/grupos/zonas seguras, la licencia no está especificada y grupos sociales avanzados no son requisito del MVP. Reabrir solo con licencia clara y necesidad concreta. |
| CombatLOG | Diferir. El MVP no requiere penalización de logout en PvP; si se aprueba después, elegir un único dueño y coordinarlo con claims, raids y zonas seguras. |
| MythicDungeons | Diferir. El primer diseño aprobado es una mazmorra pública/controlada; un plugin de instancias y party se añade solo si el recorrido lo requiere. |
| QuickShop-Hikari | Diferir. EssentialsX ofrece trade signs para comercio inicial; agregar una tienda de cofres con interfaz avanzada solo si ese flujo resulta insuficiente. |
| Nexo, Scaffolding/Extension, Geyser Rainbow | Diferir objetos/modelos y conversión. Empezar con recursos vanilla o pack incluido en el candidato RPGSkills; herramientas pagadas solo tras probar una alternativa gratuita y cobertura Java/Bedrock. Desarrollo propio es último recurso. |
| ViaVersion, ViaBackwards, ViaRewind | No incluir en Paper 26.3 salvo decisión explícita de admitir versiones Java distintas. |
| AuthMe Reloaded 6.0.1 | Incluido para el staging privado solicitado | Configuración con `online-mode=false`, `/register`, `/login` y sesiones; archivo fijado declara Paper 26.3. Probarlo con Floodgate y proteger el origen con lista de testers. Una contraseña no verifica compra ni identidad oficial. La guía oficial limita acceso a copias pagadas; conflicto y riesgo de suplantación impiden tratarlo como política aprobada para beta. Ver [opciones de acceso](../security/PLAYER_AUTHENTICATION_OPTIONS.md). |
| FastLogin | No añadir por defecto | Puede omitir login para Java premium en setups offline, pero su soporte Floodgate aparece marcado experimental por el propio proyecto y advierte de posible acceso no autorizado por conflictos de nombres. No es una solución preferida para hacer funcionar cuentas sin licencia. |
| Multiverse-Core / Inventories | Diferir: el lobby y Survival pueden compartir mundo al lanzamiento. Añadir gestión de varios mundos solo si se aprueba esa topología. |
| WorldEdit / WorldGuard | Herramientas administrativas condicionales, no stack de juego por defecto. GriefPrevention3D permite claims administrativos; añadir regiones separadas solo si una necesidad no queda cubierta. |
| AnnouncerPlus, ActionHealth, ClearLag, PlaceholderAPI, EssentialsXChat | No esenciales; añadir solo ante una necesidad concreta. spark ya viene con Paper y no requiere JAR adicional. |
| Tienda, cosméticos y pase de temporada | Sin selección | LuckPerms puede organizar grupos/permisos, pero no implementa cobros, tienda, catálogo cosmético ni pase. Definir requerimientos y comparar opciones gratuitas en una fase posterior; no añadir todavía otro stack comercial. Ver [monetización y colaboraciones](../product/MONETIZATION_AND_CREATOR_PROGRAM.md). |
| RPGCore | No construir hasta que una integración concreta entre los elegidos lo exija. Si se hace, solo adaptadores/orquestación; sin sistemas de juego propios. |

## Solapamientos que evitamos

- Una sola solución principal de progresión/mobs: RPGSkills **o** AuraSkills + MythicMobs.
- Una sola solución que posea las claims: GriefPrevention3D o SimpleGroupsAndClaims, nunca ambos. No sumar CombatLOG si se elige el paquete de claims/grupos/combate de SimpleGroupsAndClaims.
- Una sola economía (EssentialsX como candidato); VaultUnlocked es únicamente un puente API.
- Compose separa RPGSkills de Citizens+BetonQuest con carpetas de plugins y volúmenes distintos; nunca iniciar ambos perfiles simultáneamente en la VM pequeña ni activar ambas rutas de recompensa en la misma prueba.
- No instalar dos copias de EssentialsX, ni sumar plugins de chat, traducción de protocolo, mundos, tiendas o anuncios por anticipado.

## Puertas para la fase 4

1. Revisar [manifiesto, URLs, hashes y licencias](../../deploy/oci/staging/plugins.manifest.json). JARs no se publican en Git.
2. Antes de OCI, verificar región de inicio, cuota A1 libre, capacidad y costo total USD 0; sin esa evidencia no crear recursos.
3. Probar los JARs exactos en Paper 26.3/Java 25: arranque, persistencia, permisos, claims, economía y misiones por separado.
4. Ejecutar recorridos completos Java y Bedrock. Para RPGSkills: progresión, equipo, misiones, party, fases de jefe, objetivos/acertijos, controles táctiles y pack; probar ruta BetonQuest en el perfil independiente.
5. Bloquear beta si no hay ruta de misiones narrativas configurables y protección estable para 26.3. No desarrollar un reemplazo propio como primer recurso.

## Fuentes técnicas consultadas

- [Descargas de Paper](https://papermc.io/downloads/paper) y [requisitos de ejecución](https://docs.papermc.io/paper/getting-started/).
- [Versiones soportadas por Geyser](https://geysermc.org/wiki/geyser/supported-versions/) y [EssentialsX](https://essentialsx.net/downloads).
- [AuraSkills 26.3](https://hangar.papermc.io/Archy/AuraSkills/versions/), [MythicMobs](https://hangar.papermc.io/Lumine/MythicMobs) y [BetonQuest](https://hangar.papermc.io/BetonQuest/BetonQuest/versions/).
- [VaultUnlocked](https://modrinth.com/plugin/vaultunlocked/versions), [Citizens](https://www.spigotmc.org/resources/citizens.13811/history), [GriefPrevention3D](https://hangar.papermc.io/castledking/GriefPrevention3D) y [SimpleGroupsAndClaims](https://hangar.papermc.io/Simbiosis/SimpleGroupsAndClaims).
