# Validación local del staging — 2026-12-15

## Alcance

Pruebas de arranque de Docker Compose en un host local Windows/WSL2 AMD64, con heap reducido para la máquina de desarrollo. El escaneo de seguridad se hizo sobre la variante ARM64 fijada para OCI. Esto no es una prueba de la VM OCI ni de capacidad de producción.

| Pieza | Fijación observada |
|---|---|
| Paper | 26.1.2 build 74, SHA-256 registrado en el manifiesto |
| Java | 25 |
| Imagen | `itzg/minecraft-server:java25@sha256:718d0640fe134bd412a8accbe3fc6dfa5e296655e7fda2694d635d7f7a51c5df` |
| Trivy | 0.77.0, fijado por digest en CI |
| Complementos | Versiones y SHA-256 en [`plugins.manifest.json`](../../deploy/oci/staging/plugins.manifest.json); los JAR no se incluyen en Git |

`docker compose config --quiet` y la verificación de hashes del manifiesto se ejecutaron en local. Paper alcanzó `Done` tanto con el perfil principal como con el perfil alternativo de misiones. En ambos perfiles Paper indicó que 26.1.2 es cuatro releases estables anterior a 26.3 y recomendó actualizar. Esta advertencia se acepta temporalmente por la decisión de maximizar compatibilidad declarada con plugins; hay que reevaluar antes de beta. Los contenedores se detuvieron tras la prueba.

## Perfil principal: RPGSkills

Paper 26.1.2 inició con AuthMe 6.0.1, EssentialsX 2.22.0, Geyser 2.12.2, Floodgate 2.2.5, LuckPerms 5.5.95, RPGSkills 1.0.20, GriefPrevention3D 19.3.2, VaultUnlocked 2.21.0 y ViaVersion 5.13.0. ViaVersion reconoció el backend 26.1.2 y Geyser alcanzó su estado `Done`.

**RPGSkills queda bloqueado:** el listener de habilitación reportó 66 errores `Duplicate recipe ignored`; después aparecieron seis excepciones en tareas programadas, entre ellas `NoSuchFieldError: GameRule.SPAWN_PHANTOMS` y `Cannot set time in world without world clock`. El JAR declara 26.1.2, pero el arranque real no fue limpio. No se probaron progresión, misiones, raids ni pack de recursos.

AuthMe se habilitó, pero advirtió que `protectInventory` requiere PacketEvents y lo desactivó. La protección GeoIP también quedó desactivada al no haber credenciales/base de MaxMind. No se añadió PacketEvents: la protección de inventario y los límites de login quedan pendientes de decisión y prueba. El warning de Paper sobre `online-mode=false` es esperado en este staging privado y mantiene el riesgo documentado.

## Perfil alternativo: Citizens + BetonQuest

En un volumen limpio cargaron Citizens 2.0.44-SNAPSHOT build 4275, incluida su distribución con módulo `v26_1_R1`, y BetonQuest estable 3.2.0. BetonQuest cargó sus 61 componentes y completó el arranque de Paper. Se aplicó al volumen su configuración versionada con `updater.automatic: false`; tras reiniciar, ambos plugins cargaron de nuevo, Paper alcanzó `Done`, no reapareció el error SQLite de la prueba interrumpida y no se descargó otro JAR de BetonQuest.

El primer arranque descargó BetonQuest 3.3.0 al directorio `plugins/update`; se eliminó ese archivo antes del reinicio. En una instalación nueva hay que copiar la configuración después del primer inicio y antes de reiniciar; el procedimiento está en el [runbook](OCI_STAGING_PLAN.md). Esta prueba confirma arranque y persistencia básica del perfil, no autoría de misiones, NPC interactivos, recompensas, juego real ni compatibilidad Bedrock.

## Imagen ARM64: compuerta de seguridad

El escaneo local de Trivy sobre el digest ARM64 fijado encontró **45 vulnerabilidades críticas y 581 altas**. Las críticas incluyen 42 entradas de `linux-libc-dev` 6.8.0-155.155, una de Bouncy Castle `bcprov-jdk18on` 1.84, una de Scala `scala-library` 2.13.1 y una de `gosu`/stdlib v1.24.6. El reporte marca las 42 entradas de kernel sin versión corregida conocida; Bouncy Castle, Scala y gosu sí incluyen versiones corregidas. No se aplicaron supresiones ni se etiquetaron como falsos positivos.

Conforme a la compuerta del proyecto, **este digest no se despliega**. Hay que actualizar o reemplazar la imagen, volver a escanear el digest candidato y revisar las vulnerabilidades altas antes de invitar testers. El JSON completo es un artefacto local ignorado por Git; CI publicará el reporte al ejecutarse. El script `check_trivy_report.py` falla ante cualquier crítico.

## No ejecutado

- No se consultó la tenancy, región de inicio, cuotas A1 ni capacidad; no se creó una VM OCI y no se hizo una estimación real de costo.
- No se conectaron clientes Java ni Bedrock. Las pruebas de `/register`, `/login`, Floodgate, vínculo de cuentas y recorridos crossplay siguen pendientes.
- No se probaron misiones funcionales, progresión, claims, recompensas, economía ni permisos de jugador.
- No se midieron TPS/MSPT, concurrencia o desconexiones; el heap local reducido no representa la VM objetivo.
- No se ensayaron copia y restauración.

## Criterios para continuar

1. Resolver los críticos de imagen y revisar los altos; conservar el bloqueo si siguen presentes.
2. Confirmar con el propietario si PacketEvents se justifica para `protectInventory` de AuthMe, o aceptar otra configuración segura sin agregar una dependencia innecesaria.
3. Probar clientes Java/Bedrock y comandos AuthMe en staging privado solo después de superar las puertas de seguridad y de costo cero.
4. Configurar una misión sintética de Citizens + BetonQuest y evaluar recompensas sin duplicidad. Mantener RPGSkills bloqueado hasta recibir una versión corregida y repetir el arranque limpio.
5. Consultar región, cuota, capacidad y costo OCI en la cuenta antes de crear cualquier recurso.
