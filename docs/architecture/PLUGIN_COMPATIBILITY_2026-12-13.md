**Instantánea histórica:** investigación de fase 2 cerrada el 2026-12-13. La selección y los binarios vigentes se actualizaron después; usar el [stack actual](ESSENTIAL_PLUGIN_STACK_2026-12-15.md) y el [manifiesto con hashes](../../deploy/oci/staging/plugins.manifest.json).

# Investigación documental de plugins — Minecraft Java/Paper 26.1.2

> **Matriz histórica:** esta consulta describe la decisión vigente el 2026-12-13. ADR-004 cambió después la línea base a Paper 26.3/Java 25. Para recomendaciones actuales y evaluación de RPGSkills, consultar [stack esencial 26.3](ESSENTIAL_PLUGIN_STACK_2026-12-14.md). No actualizar esta matriz como si fuera una consulta nueva.

**Consulta:** 2026-12-13. **Alcance:** documentación, metadatos de versiones, licencias/precios y límites declarados. **Entorno:** ninguno; no se descargó ni instaló ningún plugin.

## Cómo leer esta matriz

- **Declarado para el parche:** la fuente nombra explícitamente 26.1.2. Es soporte del proveedor, no prueba del artefacto.
- **Declarado para familia/rango:** la fuente nombra 26.1 o un rango que incluye el objetivo; puede no distinguir el hotfix 26.1.2.
- **Parcial:** existe una mención de versión, pero no alcanza para afirmar soporte del candidato completo.
- **Descartado por política:** contradice la decisión aprobada de no pagar Scaffolding/Extension.
- Las versiones son candidatos documentales al **2026-12-13**, no una lista aprobada para producción. Toda combinación de plugins sigue sin probar.

## Plataforma objetivo

| Componente | Candidato a la fecha | Declaración consultada | Conclusión |
|---|---|---|---|
| Minecraft Java | 26.1.2 | [Lanzamiento oficial](https://www.minecraft.net/es-es/article/minecraft-java-edition-26-1-2) | Objetivo aceptado por el propietario. |
| Paper | 26.1.2; Paper API Build 74 estable | [Javadocs oficiales](https://jd.papermc.io/paper/26.1.2/) identifican `26.1.2.build.74-stable`. | Candidato documental, no instalado. Fijar binario, hash y configuración antes de staging. |
| Java | Java 25 | [Requisitos de Paper](https://docs.papermc.io/paper/getting-started/) indican Java 25 para Minecraft 26.1+. | Requisito de ejecución declarado; distribución/JDK pendiente de fijar en fase 4. |

## Plugins e integraciones candidatos

| Área / componente | Versión candidata consultada | Soporte declarado respecto a 26.1.2 | Licencia / costo visible | Estado y límite principal |
|---|---|---|---|---|
| Crossplay — Geyser-Spigot | Build de descarga vigente; identificador exacto sin pin | Geyser admite clientes Java 26.3 y Bedrock 26.40–26.70; emula Java 26.3. Si Paper no ejecuta 26.3, su guía pide ViaVersion en el backend. [Versiones](https://geysermc.org/wiki/geyser/supported-versions/) · [Setup](https://geysermc.org/wiki/geyser/setup/?host=provider) | MIT; gratuito. [Licencia](https://github.com/GeyserMC/Geyser/blob/master/LICENSE) | Candidato para Paper, sin prueba en 26.1.2. La ruta de protocolo y el endpoint Bedrock se validan en fase 4. |
| Acceso Bedrock — Floodgate-Spigot | Build vigente; no se encontró release semántica para fijar | Add-on de autenticación de Geyser; el historial del repo contiene actualización a 26.3, pero no prueba el conjunto con Paper 26.1.2. [Repositorio](https://github.com/GeyserMC/Floodgate) | MIT. [Repositorio/licencia](https://github.com/GeyserMC/Floodgate) | Candidato; depende de Geyser y de una decisión de identidad/vinculación aún pendiente. |
| Puente de protocolo — ViaVersion | 5.13.0 estable | Hangar declara Paper y rango 1.8–26.4, que cubre Paper 26.1.2 y el cliente Java 26.3 que emula Geyser. [Versión](https://hangar.papermc.io/ViaVersion/ViaVersion/versions/5.13.0/) | GPL-3.0-or-later; gratuito. [Hangar](https://hangar.papermc.io/ViaVersion/ViaVersion) | Dependencia necesaria para esta ruta Geyser/backend según la guía de Geyser. Candidato documental; los recorridos Java/Bedrock y sus limitaciones no están probados. |
| Permisos — LuckPerms Bukkit | 5.5.71-bukkit | Modrinth declara Paper/Bukkit y versiones 26.1.x–26.3, incluyendo el objetivo. [Versión](https://modrinth.com/plugin/luckperms/version/v5.5.71-bukkit) | MIT; descarga sin costo según metadatos del proyecto. | Declarado por familia; árbol de permisos y asignaciones aún no definidos. |
| Habilidades — AuraSkills | 2.4.1 | Hangar declara rango Paper 1.20–26.4, que incluye 26.1.2. [Versiones](https://hangar.papermc.io/Archy/AuraSkills/versions/) | GPL; publicación gratuita. [Proyecto](https://hangar.papermc.io/Archy/AuraSkills/) | Declaración por rango, no prueba del hotfix. RPGCore no debe duplicar XP/desbloqueos. |
| Criaturas y jefes — MythicMobs | 5.12.1 | Hangar declara 1.21.1–26.1.2. [Versiones](https://hangar.papermc.io/Lumine/MythicMobs/versions) | Publicación base gratuita; algunas funciones requieren MythicMobs Premium. [Funciones Premium](https://wiki.mythiccraft.io/mythicmobs/Premium-Features) | Declara el parche objetivo. Confirmar si las funciones gratuitas cubren Ruinas Antiguas antes de aceptar costo Premium. |
| Mazmorras — MythicDungeons | 2.1.0 | El changelog enumera 26.1, 26.2 y 26.3; no menciona el hotfix 26.1.2 de forma separada. [Changelog](https://wiki.mythiccraft.io/mythicdungeons/Changelogs?version_id=f209be0fe209d2806f7ab9dd52adf6760b6549b2) | Edición gratuita y pagada; precio/términos no verificados. [Límites gratuitos](https://wiki.mythiccraft.io/mythicdungeons/Free-Version-Differences) | Candidato de familia para Ruinas Antiguas; límites anunciados de hasta 2 mazmorras clásicas/continuas y 1 procedural. El proveedor pide confirmar los límites en el artefacto. |
| NPC — Citizens | 2.0.42 (26.1 Build #1.3) | El historial identifica la build para 26.1, sin señalar 26.1.2. [Historial](https://www.spigotmc.org/resources/citizens.13811/history) | OSL-3.0 en el repositorio. La página de Spigot clasifica el recurso como premium, pero el autor ofrece la misma versión gratis desde su sitio. [Proyecto](https://github.com/CitizensDev/Citizens2) · [descargas/versiones](https://www.spigotmc.org/resources/citizens.13811/) | Candidato de familia; confirmar parche, dependencias y traits requeridos en fase 4. |
| Misiones — BetonQuest | Estable 3.2.0 | Hangar declara 1.18–26.1.2 para la versión estable. [Versiones](https://hangar.papermc.io/BetonQuest/BetonQuest/versions/) | GPL; gratuito y open source. [Proyecto](https://hangar.papermc.io/BetonQuest/BetonQuest) | Declara el parche objetivo. Es candidato para misiones; configuración, NPC, recompensas e integración aún no están probados. |
| Economía y utilidades — EssentialsX | Estable 2.22.0 | El release declara soporte activo de Paper para 26.1.2. [Release](https://github.com/EssentialsX/Essentials/releases) | GPL-3.0; gratuito. [Repositorio](https://github.com/EssentialsX/Essentials) | Declara el parche objetivo. Candidato para utilidades y proveedor de economía; definir si será fuente de verdad del balance y probar transacciones. |
| API de economía — VaultUnlocked | 2.20.3 | Modrinth declara Paper y 26.1.x, que incluye el objetivo. [Versión](https://modrinth.com/plugin/vaultunlocked/version/qZgRzoYs) | LGPL-3.0-or-later; gratuita. | Candidato por familia; es API/puente, no reemplaza al proveedor propietario de balances. |
| Tiendas — QuickShop-Hikari | 6.3.0.4 | Modrinth declara Paper y 26.1.x; el release también corrige casos de pantallas virtuales en 26.x. [Versión](https://modrinth.com/mod/quickshop-hikari/versions) · [Release](https://github.com/QuickShop-Community/QuickShop-Hikari/releases) | AGPL-3.0-only en metadatos actuales; gratuito. [Repositorio](https://github.com/QuickShop-Community/QuickShop-Hikari) | Declaración por familia. Probar con proveedor Vault y casos de duplicación/transacción. |
| Protección — GriefPrevention upstream | 16.18.4 | Hangar declara 1.20.6–1.21; no declara 26.1.2. [Versiones](https://hangar.papermc.io/GriefPrevention/GriefPrevention/versions) | GPL; gratuito. [Proyecto](https://hangar.papermc.io/GriefPrevention/GriefPrevention) | No hay soporte declarado para la línea base. No asumir compatibilidad casual. |
| Protección — GriefPrevention3D (fork) | 19.3.0 | Hangar declara Bukkit/Paper 1.8.8–26.4, rango que incluye el objetivo. [Versiones](https://hangar.papermc.io/castledking/GriefPrevention3D/versions/) | GPL; gratuito. [Proyecto](https://hangar.papermc.io/castledking/GriefPrevention3D/) | Alternativa comunitaria, no upstream. Revisar cambios, continuidad, migración de datos y addons antes de adoptarla. |
| Objetos — Nexo | 1.29.1 | El changelog de la serie 1.29 añade soporte para 26.3 y contiene correcciones para 26.1–26.3; no aisló 26.1.2 como matriz de soporte. [Changelog](https://nexomc.com/changelog?product=nexo) | Producto pagado; precio visible sujeto a proveedor. [Producto](https://beta.nexomc.com/products/nexo) | Candidato parcial que requiere confirmar la versión objetivo; el presupuesto/compra queda fuera de ADR-003 y pendiente de decisión. |
| Conversión automática — Scaffolding + ScaffoldingExtension | 1.2.1; requiere Nexo 1.26+ y Geyser 2.11.0-SNAPSHOT+ | No hay combinación probada ni declaración específica para la línea base. [Producto/requisitos](https://nexomc.com/products/scaffolding) | €39,99. | Descartado por la política aprobada de no pagar Scaffolding/Extension. No descargar ni contratar. |
| Mapping/pack Bedrock — Geyser Rainbow | Soporte anunciado para 26.3; requiere Fabric y Fabric API en el cliente autor | El repositorio marca herramienta experimental de cliente y no declara explícitamente 26.1.2. [Repo/uso](https://github.com/GeyserMC/Rainbow) · [Packs Geyser](https://geysermc.org/wiki/geyser/packs/) | Código abierto; repositorio contiene licencias GPL-3.0 y LGPL-3.0. | Alternativa gratuita para contenido simple/compatible; no equivale al conversor Scaffolding. La autoría/mapping manual y el objetivo del artefacto requieren evaluación en fase 4. |
| Perfilado — spark | Versión incluida con Paper | Paper incluye spark desde 1.21. [Guía oficial](https://docs.papermc.io/paper/profiling/) | Incluido con Paper; spark es open source. | No añadir plugin separado al inicio salvo que se necesite otro profiler. |

## Evaluación de alcance

1. **La línea base resuelve dos vacíos de soporte estable.** EssentialsX 2.22.0 y BetonQuest 3.2.0 declaran el parche 26.1.2; son candidatos para utilidades/economía y misiones, respectivamente. La propiedad del balance y la integración funcional siguen pendientes.
2. **Crossplay añade una dependencia.** Geyser emula Java 26.3; para Paper 26.1.2 sus guías indican ViaVersion. El release estable 5.13.0 cubre ambos extremos por rango, pero el flujo con Floodgate no se ha ejecutado.
3. **Declaración no equivale a prueba integrada.** Citizens, AuraSkills, MythicDungeons y algunos otros se basan en familia/rango, no declaración expresa del hotfix. Cada combinación se debe revisar en staging.
4. **La primera mazmorra tiene candidatos modulares.** MythicMobs aporta criaturas/jefes y MythicDungeons gestión de contenido; cobertura del diseño, límites gratuitos y reglas de party siguen por comprobar.
5. **El pipeline gratuito tiene brechas.** Rainbow/manual no equivale a conversión automática; además, Rainbow no declara explícitamente el objetivo 26.1.2.
6. **RPGCore no debe crear un dominio paralelo.** Su función futura queda restringida a adaptadores y orquestación. No es dueño de progreso, party, mazmorras, economía ni almacenamiento.
7. **spark viene con Paper.** No se necesita un plugin independiente en el baseline.

## Próximas acciones

- La [revisión del servidor de referencia](FRIEND_SERVER_PLUGIN_REVIEW_2026-12-14.md) identifica duplicados y candidatos, pero no modifica las decisiones de versión de Goldcraft ni demuestra compatibilidad integrada.
- Fase 3 dejó diseños documentales de amenazas, privacidad, operación y staging. Antes de fase 4 siguen pendientes dueño de datos/economía, identidad, política de menores, licencias, tope de gasto, cuotas/recursos de la tenancy y aprobación/validación de recuperación. Consultar [roadmap](../backlog/ROADMAP.md) y [registro de decisiones](../adr/DECISIONS.md).
- Antes de fase 4, volver a consultar proveedores y fijar binarios/hashes exactos de Paper 26.1.2, Java, ViaVersion y los plugins aprobados.
- Fase 4 en staging OCI: probar acceso Java/Bedrock, Geyser/Floodgate/ViaVersion, recursos, misiones, transacciones, mazmorra, rendimiento y recuperación; registrar los resultados con entorno y evidencia.

## Fuentes primarias consultadas

Los enlaces de las tablas dirigen a documentación, releases o metadatos directos de los proveedores. Fecha de corte: **2026-12-13**. Precios, versiones y rangos deben verificarse otra vez antes de comprar o instalar.
