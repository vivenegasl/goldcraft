# Stack esencial de plugins — Goldcraft 26.1.2

**Actualizado:** 2026-12-15. **Estado:** pruebas locales de arranque realizadas, sin validación de juego ni aprobación para beta. RPGSkills 1.0.20 está bloqueado por errores observados. Citizens + BetonQuest 3.2.0 sí cargaron en perfil limpio, pero no se probaron misiones. El digest de imagen está bloqueado por hallazgos críticos de Trivy. Ver [informe de validación local](../ops/LOCAL_STAGING_VALIDATION_2026-12-15.md). La decisión de volver a Paper 26.1.2 está en [ADR-006](../adr/ADR-006-paper-26-1-2-plugin-compatibility.md); binarios y hashes están en el [manifiesto](../../deploy/oci/staging/plugins.manifest.json).

## Por qué Paper 26.1.2

El objetivo es usar archivos de plugin que declaran expresamente soporte para la versión exacta: RPGSkills 1.0.20, EssentialsX 2.22.0, BetonQuest 3.2.0, LuckPerms 5.5.95, AuthMe 6.0.1 y VaultUnlocked 2.21.0 listan 26.1.2. Paper 26.1.2 build 74 es el último build estable que devuelve la API oficial consultada el 2026-12-15, publicado el 2026-07-06. Paper 26.1+ requiere Java 25.

Geyser emula un cliente Java 26.3. Su guía requiere ViaVersion cuando el servidor no corre 26.3, por lo que ViaVersion 5.13.0 queda en ambos perfiles. El recorrido Bedrock aún no se ha probado. El costo de esta elección es usar una rama de Paper cuyo último build estable conocido es de julio; antes de beta se debe reevaluar si 26.1.2 sigue recibiendo fixes necesarios.

## Perfiles fijados

| Área | Candidato fijado | Uso y límite |
|---|---|---|
| Servidor | Paper 26.1.2 build 74 estable + Java 25 | JAR por SHA-256 e imagen ARM64 por digest. Paper alcanzó `Done` en ambos perfiles locales. El digest está bloqueado por 45 hallazgos críticos y 581 altos en Trivy; nunca abrir con esta versión un mundo que ya arrancó en 26.3. |
| Acceso/crossplay | AuthMe Reloaded 6.0.1, Geyser 2.12.2 build 1337, Floodgate 2.2.5 build 141, ViaVersion 5.13.0 | Los plugins cargaron. AuthMe avisa que `protectInventory` se desactiva sin PacketEvents; GeoIP también queda desactivado sin credenciales/base. `/register`, `/login`, clientes y cruce de identidades no se probaron. |
| Permisos | LuckPerms Bukkit 5.5.95 | Grupos y permisos. No configurar privilegios de staff hasta acordar el modelo. |
| Comandos/economía | EssentialsX Core 2.22.0 + VaultUnlocked 2.21.0 | EssentialsX es el único dueño candidato del saldo; VaultUnlocked solo expone una API si otro plugin la necesita. La propiedad y las reglas de recompensas siguen sin aprobarse. |
| Claims | GriefPrevention3D 19.3.2 | El fork declara un rango que incluye 26.1.2. Revisar procedencia, licencia GPL, persistencia, permisos y migración antes de adoptarlo. |
| Habilidades/misiones integradas | RPGSkills 1.0.20 | Archivo específico para 26.1.2, pero no pasa la verificación de arranque local: emitió 66 errores por recetas duplicadas y seis excepciones en tareas del mundo (`SPAWN_PHANTOMS` inexistente y mundo sin reloj). Bloqueado hasta corrección del proveedor; licencia ARR y código privado limitan distribución. |
| Misiones narrativas alternativas | Citizens 2.0.44 build 4275 (JAR de distribución con módulo v26_1_R1) + BetonQuest 3.2.0 | Perfil y volumen separados de RPGSkills. BetonQuest es release estable que declara hasta 26.1.2; Citizens es un snapshot fijado por hash. La configuración versionada desactiva su auto-descarga de actualizaciones; aplicarla al perfil después del primer arranque y antes de cualquier reinicio. Probar esta ruta por separado y nunca activar dos dueños de recompensas a la vez. |

Todos los JAR permanecen fuera de Git. No añadir EssentialsXChat, Vault, AuraSkills, MythicMobs, AuthMeReloaded extras ni otro plugin que duplique responsabilidades sin una carencia demostrada.

## Lo que falta verificar

1. Descargar JARs desde las fuentes indicadas, verificar cada hash y comprobar que el manifiesto no conserva artefactos de 26.3.
2. Para RPGSkills, obtener una versión corregida del proveedor y repetir el arranque limpio; 1.0.20 ya se probó y quedó bloqueado por errores y excepciones.
3. La ruta de arranque Citizens + BetonQuest sí se probó en un volumen limpio; aplicar la configuración fijada de BetonQuest tras el primer arranque y confirmar que un reinicio conserva 3.2.0. Falta autorar y jugar misiones sin pagos duplicados.
4. Resolver los hallazgos críticos y revisar los altos del escaneo Trivy antes de desplegar o invitar testers.
5. Probar clientes Java y Bedrock reales, Geyser/Floodgate/ViaVersion, registro AuthMe, permisos, claims, progresión, economía, persistencia, copia/restauración y límites ARM64.
6. Consultar de nuevo los releases oficiales de Paper y las fichas/licencias de plugins antes de abrir beta.

La tenencia/capacidad OCI y costo total USD 0 siguen sin comprobarse desde este entorno. Por eso no se crea una VM. La secuencia local reproducible y la puerta OCI están en el [plan de staging](../ops/OCI_STAGING_PLAN.md).

## Fuentes principales

- [Paper builds API](https://fill.papermc.io/v3/projects/paper/versions/26.1.2/builds) y [requisito Java](https://docs.papermc.io/paper/getting-started/).
- [Geyser: instalación y requisito de ViaVersion](https://geysermc.org/wiki/geyser/setup/?host=provider) y [versiones soportadas](https://geysermc.org/wiki/geyser/supported-versions/).
- [RPGSkills 1.0.20](https://modrinth.com/plugin/rpgskills/version/1.0.20), [EssentialsX 2.22.0](https://modrinth.com/plugin/essentialsx/version/nY6VN1XH), [BetonQuest 3.2.0](https://hangar.papermc.io/BetonQuest/BetonQuest/versions/3.2.0), [ViaVersion 5.13.0](https://modrinth.com/plugin/viaversion/version/pUWEudRB).
