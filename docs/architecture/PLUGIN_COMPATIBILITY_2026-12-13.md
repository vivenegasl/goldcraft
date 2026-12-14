# Investigación documental de plugins — Minecraft 26.3

**Consulta:** 2026-12-13. **Alcance:** documentación, metadatos de versiones, licencias/precios y límites declarados. **Entorno:** ninguno; no se descargó ni instaló ningún plugin.

## Cómo leer esta matriz

- **Declarado:** una fuente del proyecto/proveedor nombra 26.3 o un rango que lo incluye. No significa que el artefacto haya arrancado en Paper.
- **Solo desarrollo:** 26.3 aparece únicamente en una build snapshot/dev o no hay release estable que lo declare.
- **Sin declaración suficiente:** se encontró una referencia a 26.x o un adaptador de versión, pero no una afirmación exacta que permita fijar la combinación.
- **Descartado por política:** contradice la decisión aprobada de no pagar Scaffolding/Extension.
- Las versiones aquí son candidatos documentales al **2026-12-13**, no una lista aprobada para producción. Toda combinación de plugins sigue sin probar.

## Plataforma objetivo

| Componente | Candidato a la fecha | Declaración consultada | Conclusión |
|---|---|---|---|
| Minecraft Java | 26.3 | [Lanzamiento oficial 26.3](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-3) | Objetivo aceptado por el propietario. |
| Paper | 26.3 Build #277 | [Catálogo oficial](https://papermc.io/downloads/paper) mostraba Build #277 como estable; Paper 26.4 aparecía experimental. | Candidato de servidor, no instalado. Capturar hash/build vigente al preparar staging. |
| Java | Java 25 | [Requisitos de Paper](https://docs.papermc.io/paper/getting-started/) indican Java 25 para Minecraft 26.1+. | Requisito de ejecución declarado; versión de distribución/JDK pendiente de fijar en fase 4. |

## Plugins e integraciones candidatos

| Área / componente | Versión candidata consultada | Soporte declarado para 26.3 | Licencia / costo visible | Estado y límite principal |
|---|---|---|---|---|
| Crossplay — Geyser-Spigot | Build de descarga vigente; identificador exacto sin pin | Geyser declara Java 26.3 y Bedrock 26.40–26.70; emula cliente Java 26.3. [Versiones](https://geysermc.org/wiki/geyser/supported-versions/) · [Setup Paper](https://geysermc.org/wiki/geyser/setup/) | MIT; proyecto gratuito. [Licencia](https://github.com/GeyserMC/Geyser/blob/master/LICENSE) · [FAQ](https://github.com/GeyserMC/Geyser/wiki/FAQ) | Declarado. El artefacto servido es de actualización frecuente; registrar versión/hash en fase 4. Para Bedrock se requiere configurar el endpoint/puerto correspondiente. |
| Acceso Bedrock — Floodgate-Spigot | Build vigente; no se encontró release semántica que pin | El repositorio registró actualización a 26.3 el 2026-09-17; no determina por sí solo qué binario actual debe fijarse. [Historial del repositorio](https://github.com/GeyserMC/Floodgate/commits) | MIT. [Repositorio y licencia](https://github.com/GeyserMC/Floodgate) | Declaración de código, artefacto sin pin. Depende de Geyser y de la política de identidad/vinculación, que sigue pendiente. |
| Permisos — LuckPerms Bukkit | 5.5.71-bukkit | Modrinth declara Paper/Bukkit y Minecraft 26.3. [Versión](https://modrinth.com/plugin/luckperms/version/v5.5.71-bukkit) | MIT; descarga sin costo, según metadatos del proyecto. | Declarado. Candidato; árbol de permisos y asignaciones aún no definidos. |
| Habilidades — AuraSkills | 2.4.0 | Hangar declara Paper 1.20–26.3 y añade soporte 26.3 en esta versión. [Versión](https://hangar.papermc.io/Archy/AuraSkills/versions/2.4.0) | GPL; publicación gratuita en Hangar. [Proyecto](https://hangar.papermc.io/Archy/AuraSkills/) | Declarado. No asignar a RPGCore reglas de XP/desbloqueo que dupliquen el plugin. |
| Criaturas y jefes — MythicMobs | 5.14.0 | Hangar declara Paper 1.21.1–26.3. [Versiones](https://hangar.papermc.io/Lumine/MythicMobs/versions) | Hay publicación base gratuita; funciones adicionales requieren MythicMobs Premium. [Funciones Premium](https://wiki.mythiccraft.io/mythicmobs/Premium-Features) | Declarado. Revisar si la mazmorra puede diseñarse con funciones base antes de considerar contenido Premium. |
| Mazmorras — MythicDungeons | 2.1.0 | Changelog declara Minecraft 26.1, 26.2 y 26.3. [Changelog](https://wiki.mythiccraft.io/mythicdungeons/Changelogs?version_id=f209be0fe209d2806f7ab9dd52adf6760b6549b2) | Hay edición gratuita y edición pagada; precio vigente y términos detallados no verificados. [Límites gratuitos](https://wiki.mythiccraft.io/mythicdungeons/Free-Version-Differences) | Candidato declarado para evaluar Ruinas Antiguas; el nivel gratuito indica hasta 2 mazmorras clásicas/continuas y 1 procedural. El proveedor pide verificar los límites en el binario descargado. No demuestra que cumpla todos los acertijos/encuentros del diseño. |
| NPC — Citizens | 2.0.44 (26.3 Build #4) | La lista de versiones identifica explícitamente esa build para 26.3. [Historial](https://www.spigotmc.org/resources/citizens.13811/history); el repo incluye el adaptador `v26_3_R1`. [Código](https://github.com/CitizensDev/Citizens2) | OSL-3.0 en el repositorio. Spigot clasifica la página como premium, pero el autor indica que ofrece esa misma versión gratis desde su sitio. [Licencia/proyecto](https://github.com/CitizensDev/Citizens2) · [descargas/versiones](https://www.spigotmc.org/resources/citizens.13811/) | Declarado por build. La 2.0.45 actual se identifica para 26.4; no asumir que es la elección para Paper 26.3. |
| Misiones — BetonQuest | Estable 3.2.0; desarrollo 3.4.0-DEV-47 | La estable declara hasta 26.1.2; la DEV-47 declara 1.18–26.4.1. [Versiones](https://hangar.papermc.io/BetonQuest/BetonQuest/versions/) | GPL y gratuito/open source. [Proyecto](https://hangar.papermc.io/BetonQuest/BetonQuest) | Solo desarrollo para 26.3. No se recomienda fijar una build DEV como base de beta; falta candidato estable declarado para misiones. |
| Economía y utilidades — EssentialsX | Estable 2.22.0; snapshot 2.22.1-SNAPSHOT | Release estable declara 26.1.2 y 1.21.11; la rama actual declara 26.3, pero corresponde al desarrollo 2.22.1-SNAPSHOT. [Releases](https://github.com/EssentialsX/Essentials/releases) · [README/rama actual](https://github.com/EssentialsX/Essentials) | GPL-3.0, gratuito. [Repositorio](https://github.com/EssentialsX/Essentials) | Solo desarrollo para 26.3. Sin versión estable declarada; la economía base del MVP sigue sin candidato estable confirmado. |
| API de economía — VaultUnlocked | 2.20.3 | Publicación declara Paper y soporte añadido para 26.3. [Versión](https://modrinth.com/plugin/vaultunlocked/version/qZgRzoYs) | LGPL-3.0-or-later; gratuita. | Declarado. Es una API/puente, no reemplaza por sí sola al proveedor que posee los balances. |
| Tiendas — QuickShop-Hikari | 6.3.0.4 | Release corrigió compatibilidad de pantallas virtuales para Minecraft 26.x y publicó corrección de seguridad de comercio. [Release](https://github.com/QuickShop-Community/QuickShop-Hikari/releases) | Código dual GPLv3/AGPLv3; gratuito. [Repositorio](https://github.com/QuickShop-Community/QuickShop-Hikari) | Declaración 26.x, sin una lista exacta que aislara 26.3 en esta release. Debe verificarse con Paper, proveedor Vault y pruebas de duplicación/transacción. |
| Protección — GriefPrevention upstream | 16.18.4 | Hangar declara 1.20.6–1.21; no declara 26.3. [Versiones](https://hangar.papermc.io/GriefPrevention/GriefPrevention/versions) | GPL; gratuito. [Proyecto](https://hangar.papermc.io/GriefPrevention/GriefPrevention) | No cumple la declaración objetivo. No tratar la compatibilidad casual como soporte. |
| Protección — GriefPrevention3D (fork) | 19.3.0 | Hangar declara Bukkit/Paper 1.8.8–26.4, rango que incluye 26.3. [Versiones](https://hangar.papermc.io/castledking/GriefPrevention3D/versions/) | GPL; gratuito. [Proyecto](https://hangar.papermc.io/castledking/GriefPrevention3D/) | Alternativa comunitaria, no upstream. Requiere revisar cambios, continuidad, migración de datos y compatibilidad de addons antes de adoptarla. |
| Objetos — Nexo | 1.29.1 | La serie 1.29 añade soporte de 26.3; 1.29.1 corrige casos de recursos en 26.3. [Changelog](https://nexomc.com/changelog?product=nexo) | Precio visible actual: €19,99; se rige por términos comerciales del proveedor. [Producto](https://beta.nexomc.com/products/nexo) | Candidato declarado, pero pago. El presupuesto/compra de Nexo queda fuera de ADR-003 y pendiente de decisión propia. |
| Conversión automática — Scaffolding + ScaffoldingExtension | 1.2.1; requiere Nexo 1.26+ y Geyser 2.11.0-SNAPSHOT+ | No se encontró una matriz de la combinación instalada. El proveedor enumera esos prerrequisitos. [Producto y requisitos](https://nexomc.com/products/scaffolding) | €39,99. El acceso se vende bajo términos del proveedor. | Descartado por la política aprobada de no pagar Scaffolding/Extension. No descargar ni contratar. |
| Mapping/pack Bedrock — Geyser Rainbow | Soporte anunciado para Minecraft 26.3; requiere Fabric y Fabric API en el cliente de quien genera | El repo explica que es mod del cliente y exporta mappings y Bedrock pack; su estado es experimental. [Repo y uso](https://github.com/GeyserMC/Rainbow) · [Integración de packs Geyser](https://geysermc.org/wiki/geyser/packs/) | Código abierto; el repositorio contiene licencias GPL-3.0 y LGPL-3.0. | Alternativa sin costo para mapear contenido simple/compatible. No sustituye todo el flujo de conversión automático de Scaffolding; puede requerir pack/mappings manuales y verificación del artefacto en fase 4. |
| Perfilado — spark | Versión incluida con Paper | Paper incluye spark desde 1.21. [Guía oficial](https://docs.papermc.io/paper/profiling/) | Incluido con Paper; spark es open source. | No añadir plugin separado al inicio salvo que se necesite una versión nueva del profiler empaquetado. |

## Evaluación de alcance

1. **No hay una pila validada.** La tabla mezcla compatibilidad declarada con builds de desarrollo. La única comprobación disponible aquí es documental.
2. **Misiones y economía son brechas de release estable.** BetonQuest 3.2.0 estable y EssentialsX 2.22.0 estable no declaran 26.3; sus builds de desarrollo sí aparecen con ese rango. No seleccionar las snapshots como solución de beta sin un control de riesgo aceptado.
3. **La primera mazmorra tiene un candidato modular.** MythicMobs aporta criaturas/jefes y MythicDungeons aporta gestión de mazmorra/parties. Su cobertura del diseño Ruinas Antiguas y sus límites gratuitos siguen por comprobar en fase 4.
4. **El pipeline sin costo es posible, pero no equivalente a la conversión automática comprada.** Geyser Rainbow genera mappings/packs para contenido compatible; los recursos Bedrock y ajustes que no traduzca necesitarán trabajo manual. Se evaluará ese flujo en staging antes de proponer código propio.
5. **RPGCore no debe crear un dominio paralelo.** Su función futura queda restringida a adaptadores y orquestación. No es dueño de progreso, party, dungeons, economía ni almacenamiento.
6. **spark no necesita añadirse como plugin independiente al baseline Paper.** La versión empaquetada se puede usar para inspección cuando exista servidor.

## Próximas acciones

- Fase 3: cerrar dueño de datos/economía, identidad, amenazas, privacidad, licencias, costos y plan de recuperación; evaluar si se acepta alguna versión DEV o se espera release estable.
- Antes de fase 4, volver a consultar los proveedores y fijar versiones/hashes exactos de Paper, Java y cada plugin aprobado.
- Fase 4 en staging OCI: instalar y verificar; cubrir acceso y recorridos Java/Bedrock, recursos, misión, transacciones, mazmorra, rendimiento y recuperación. Registrar cada resultado como probado/no probado con entorno y evidencia.

## Fuentes primarias consultadas

Los enlaces incluidos en las tablas apuntan a documentación del fabricante/proyecto, release o metadatos directos. Fecha de corte de la revisión: **2026-12-13**. Los precios, versiones y rangos de soporte deben volver a verificarse antes de comprar o instalar.
