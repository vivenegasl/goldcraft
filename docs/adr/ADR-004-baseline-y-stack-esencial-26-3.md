# ADR-004: Línea base 26.3 y selección mínima de plugins

**Estado:** aceptada como dirección de planificación por el propietario — 2026-12-14. Los plugins y artefactos siguen pendientes de prueba y aprobación técnica para beta.

## Contexto

ADR-002 eligió Paper 26.1.2 para seguir los releases estables de EssentialsX y BetonQuest. El propietario aclaró que el servidor de referencia usa 26.3 y que EssentialsX también funciona allí, y pidió reducir el conjunto de plugins a lo esencial. Paper 26.3 y Java 25 están disponibles; Geyser emula Java 26.3. La combinación integrada de Goldcraft sigue sin probar.

## Decisión

1. Sustituir la línea base documental de Paper 26.1.2 por Paper 26.3/Java 25. Esta decisión supersede ADR-002.
2. No añadir ViaVersion para la ruta Bedrock cuando el backend sea Paper 26.3. Se considerará solo si se aprueba soporte para clientes Java de otras versiones.
3. Reducir el stack al conjunto mínimo descrito en [stack esencial](../architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md). Evaluar primero RPGSkills como posible sustituto de AuraSkills + MythicMobs, según la preferencia del propietario; no instalar los dos diseños a la vez.
4. Mantener como requisitos de producto la misión narrativa configurable, la protección de parcelas, economía y crossplay. Un candidato sin soporte estable, licencia clara o prueba de recorrido no se considera validado ni puede bloquearse dentro del alcance del producto.
5. Mantener el ingreso normal fluido: Java con autenticación oficial, Bedrock mediante Floodgate; no añadir registro/contraseña AuthMe sin necesidad aprobada.

## Consecuencias positivas

- Alinea el backend y la versión Java que emula Geyser, eliminando una capa de traducción innecesaria para Bedrock.
- Puede reducir duplicación al evaluar RPGSkills como integración única de habilidades, equipo, criaturas y raids.
- Deja fuera las tiendas avanzadas, conversores, gestores de mundos y utilidades adicionales; EssentialsX ofrece comercio básico por signos.

## Consecuencias negativas y mitigaciones

- EssentialsX declara 26.3 soportado con prioridad baja, y puede retirar ese soporte en releases futuros; fijar una versión comprobada para la beta y monitorear al proveedor.
- BetonQuest estable 3.2.0 no declara 26.3; el build 3.4.0-DEV-47 sí incluye 26.3 dentro de su rango, pero es desarrollo. No usarlo en producción sin prueba y release estable, o sustituirlo por alternativa existente.
- RPGSkills 1.0.24 tiene build 26.3, pero código privado, licencia ARR, baja adopción y pack de recursos beta; evaluar soporte, persistencia, rendimiento, compatibilidad Bedrock, autoría de misiones y migración en staging.
- GriefPrevention3D es un fork GPL que declara rango Paper/Bukkit incluyendo 26.3, pero tiene menos trayectoria/adopción que upstream; probar configuración, permisos, persistencia y migración. SimpleGroupsAndClaims ofrece más funciones en un solo plugin, pero su licencia no aparece especificada, por lo que no se selecciona para un producto comercial sin aclarar términos.
- Las tiendas avanzadas, recursos/modelos personalizados y mazmorras instanciadas se añaden solo si el comercio por signos y el primer diseño público resultan insuficientes.

## Referencias

- [Paper 26.3 Build 277](https://papermc.io/downloads/paper), [requisito Java 25](https://docs.papermc.io/paper/getting-started/) y [Geyser: soporte 26.3 / Bedrock](https://geysermc.org/wiki/geyser/supported-versions/), consultados el 2026-12-14.
- [Soporte de EssentialsX](https://essentialsx.net/downloads), [RPGSkills 1.0.24 para 26.3](https://modrinth.com/plugin/rpgskills/version/1.0.24), [funciones RPGSkills](https://chw3021.github.io/rpgskills-site/features/) y [licencia/publicación](https://modrinth.com/plugin/rpgskills), consultados el 2026-12-14.
- [Versiones BetonQuest](https://hangar.papermc.io/BetonQuest/BetonQuest/versions), [Citizens](https://www.spigotmc.org/resources/citizens.13811/history), [GriefPrevention3D](https://hangar.papermc.io/castledking/GriefPrevention3D) y [SimpleGroupsAndClaims 2.0](https://hangar.papermc.io/Simbiosis/SimpleGroupsAndClaims/versions/2.0/), consultados el 2026-12-14.
