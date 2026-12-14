# Stack esencial de plugins — Goldcraft 26.3

**Revisado:** 2026-12-14. **Estado:** propuesta de selección documental; nada está instalado ni probado en Goldcraft. El alcance de producto no cambia. La definición de "esencial" es el menor conjunto de responsabilidades que cubre el lanzamiento, no una aprobación ciega de cada JAR.

## Línea base

- Minecraft Java/Paper **26.3**, Paper Build **277 estable** consultado el 2026-12-14, con **Java 25**. Fijar artefacto, hash y configuración al preparar staging.
- Geyser emula un cliente Java 26.3. En un backend Paper 26.3 no hace falta ViaVersion para Bedrock; añadirlo solo si Goldcraft decide admitir clientes Java de otras versiones. [Paper](https://papermc.io/downloads/paper) · [requisito Java de Paper](https://docs.papermc.io/paper/getting-started/) · [versiones de Geyser](https://geysermc.org/wiki/geyser/supported-versions/).
- Compatibilidad declarada por un proveedor no demuestra que el artefacto arranque ni que el conjunto funcione integrado.

## Conjunto mínimo recomendado para validar

| Responsabilidad | Candidato | Decisión y límite |
|---|---|---|
| Motor | Paper 26.3 + Java 25 | Base documental; fijar build/hash en fase 4. |
| Crossplay Bedrock | Geyser-Spigot + Floodgate-Spigot | Mantener ambos para el alcance Java/Bedrock. La ruta propuesta mantiene verificación oficial para Java y deja entrar a Bedrock autenticado mediante Floodgate, sin exigirle Java Edition. Elegir builds de descarga vigentes y ensayar acceso, identidad y recorrido móvil. No significa habilitar clientes sin licencia oficial. |
| Grupos y permisos | LuckPerms | Candidato para grupos de apoyo, creadores y staff con permisos separados; no cobra, no es tienda y no crea cosméticos ni pases. |
| Comandos, economía y comercio básico | EssentialsX Core | Una sola copia del JAR principal y un único dueño candidato del saldo. Sus trade signs permiten intercambios con stock y precio definidos, suficiente para empezar sin otro plugin de tienda. El proyecto declara 26.3 soportado, pero no prioritario; el amigo reporta uso en su servidor, aún falta validar el artefacto/log de esa instancia. No instalar AuthMe ni EssentialsXChat por defecto. [Soporte de EssentialsX](https://essentialsx.net/downloads) · [funciones de economía/signos](https://github.com/EssentialsX/Essentials/wiki/Home). |
| Habilidades, equipo, criaturas y raids | **RPGSkills 1.0.24 como candidato preferido para evaluar primero** | Su publicación lista un JAR específico para 26.3 y agrupa clases/habilidades, equipo, criaturas, raids, grupos y misiones ligadas a NPC tras encontrar botín de estructuras. Evaluarlo como reemplazo de AuraSkills + MythicMobs, nunca apilado con ambos sin una carencia probada. El código es privado, la licencia publicada es ARR, la adopción pública es pequeña y el pack de recursos figura beta; sus misiones no acreditan todavía autoría de las cadenas narrativas Goldcraft. [Versión 26.3](https://modrinth.com/plugin/rpgskills/version/1.0.24) · [funciones](https://chw3021.github.io/rpgskills-site/features/) · [soporte y pack](https://chw3021.github.io/rpgskills-site/support/) · [licencia/publicación](https://modrinth.com/plugin/rpgskills). |
| NPC y misiones narrativas propias | Citizens + BetonQuest, **solo si RPGSkills no cubre el requisito de autoría** | Citizens 2.0.44 (26.3 Build #4) es candidato. BetonQuest estable 3.2.0 declara hasta 26.1.2; la publicación 3.4.0-DEV-47 declara un rango que incluye 26.3, pero es de desarrollo. No depender de un build DEV en producción: probarlo en staging o elegir una alternativa compatible antes de beta. [Citizens](https://www.spigotmc.org/resources/citizens.13811/history) · [versiones BetonQuest](https://hangar.papermc.io/BetonQuest/BetonQuest/versions/). |
| Protección de parcelas | GriefPrevention3D 19.3.0 como candidato | La publicación declara compatibilidad Bukkit/Paper que incluye 26.3 y licencia GPL; permite claims personales y administrativos. Es un fork comunitario con una base pública pequeña; revisar procedencia, configuración y migración en staging. Como grupos/gremios avanzados están fuera del MVP, no añadimos otro plugin social solo para claims. [Versiones](https://hangar.papermc.io/castledking/GriefPrevention3D/versions/) · [funciones/licencia](https://hangar.papermc.io/castledking/GriefPrevention3D). |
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
| AuthMeReloaded | Condicional, fuera del conjunto mínimo | Sí ofrece `/register` y `/login` con sesión. Para aceptar Java sin cuenta oficial se requeriría `online-mode=false`; eso desactiva la verificación oficial de identidad y entra en conflicto con las Minecraft Usage Guidelines, que reservan acceso al servidor a copias genuinas pagadas. La versión 6.0.1 mostrada en el inventario de referencia tiene una publicación consultada con versiones declaradas hasta 26.2, no 26.3. No instalar ni dar por compatible; ver [opciones de acceso](../security/PLAYER_AUTHENTICATION_OPTIONS.md). AuthMe puede verificar por separado cuentas Java legítimas para omitir contraseña, con requisitos como PacketEvents en conexión directa. |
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
- No usar en conjunto RPGSkills y BetonQuest como dos dueños de las mismas misiones hasta acordar qué sistema aporta la cadena narrativa y cómo se evita el doble pago.
- No instalar dos copias de EssentialsX, ni sumar plugins de chat, traducción de protocolo, mundos, tiendas o anuncios por anticipado.

## Puertas para la fase 4

1. Confirmar licencias, procedencia y hashes. Revisar especialmente RPGSkills (ARR/código privado), GriefPrevention3D (fork GPL) y cualquier build de BetonQuest. No considerar SimpleGroupsAndClaims hasta aclarar su licencia.
2. Probar JARs exactos en staging aislado Paper 26.3/Java 25: arranque, persistencia, permisos, claims, recompensas sin duplicación y restauración.
3. Ejecutar recorridos completos Java y Bedrock. Para RPGSkills: progresión, equipo, misiones, party, tres fases de jefe, objetivos/acertijos, controles táctiles y distribución del pack; comparar con AuraSkills + MythicMobs si no cubre el MVP.
4. Bloquear beta si no hay ruta de misiones narrativas configurables y protección de parcelas estable para 26.3. No desarrollar un reemplazo propio como primer recurso.

## Fuentes técnicas consultadas

- [Descargas de Paper](https://papermc.io/downloads/paper) y [requisitos de ejecución](https://docs.papermc.io/paper/getting-started/).
- [Versiones soportadas por Geyser](https://geysermc.org/wiki/geyser/supported-versions/) y [EssentialsX](https://essentialsx.net/downloads).
- [AuraSkills 26.3](https://hangar.papermc.io/Archy/AuraSkills/versions/), [MythicMobs](https://hangar.papermc.io/Lumine/MythicMobs) y [BetonQuest](https://hangar.papermc.io/BetonQuest/BetonQuest/versions/).
- [VaultUnlocked](https://modrinth.com/plugin/vaultunlocked/versions), [Citizens](https://www.spigotmc.org/resources/citizens.13811/history), [GriefPrevention3D](https://hangar.papermc.io/castledking/GriefPrevention3D) y [SimpleGroupsAndClaims](https://hangar.papermc.io/Simbiosis/SimpleGroupsAndClaims).
