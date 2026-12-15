# Staging Goldcraft con Docker en OCI

**Estado al 2026-12-15:** Compose, artefactos y hashes se validaron localmente; Paper 26.1.2 arrancó en ambos perfiles. RPGSkills falló y queda bloqueado. El digest ARM64 produjo 45 hallazgos críticos y 581 altos de Trivy, por lo que el despliegue está bloqueado. No hay VM ni instalación en OCI. El entorno de trabajo no tiene OCI CLI, perfil de tenancy ni conexión a la consola; región, cuotas libres, capacidad y costo cero siguen sin comprobarse. Consulta el [informe local](LOCAL_STAGING_VALIDATION_2026-12-15.md).

## Diseño aprobado para la evaluación

- Una VM Ubuntu 24.04 ARM64 con Docker Engine y Docker Compose, únicamente en la región de inicio de la tenancy.
- Paper 26.1.2 build 74 con Java 25 dentro del contenedor fijado por digest. La imagen incluye variantes ARM64 y AMD64; la VM objetivo es ARM64.
- Un contenedor activo a la vez y un volumen Docker persistente para `/data`. No se agregan Kubernetes, base de datos separada ni panel.
- El perfil principal evalúa RPGSkills. El perfil `betonquest-eval` usa otra carpeta de plugins y volumen para evaluar Citizens + BetonQuest con datos separados. Detener un perfil antes de iniciar el otro en la VM de 2 OCPU/12 GB.
- `AuthMe` y `ONLINE_MODE=false` se limitan al staging privado solicitado. `/register`, `/login` y sesiones conservan el flujo usual de comandos; probar su duración y el acceso Bedrock con datos sintéticos. El acceso queda cerrado a la lista de IP de testers en las reglas OCI durante ventanas acordadas.
- RCON y Query están desactivados. SSH solo desde la IP del administrador. No se exponen consolas o puertos de administración a Internet.
- JARs, datos de Floodgate, configuraciones generadas, contraseñas, mundos y respaldos permanecen fuera de Git. El manifiesto y el procedimiento sí se versionan.

## Puerta obligatoria de costo cero y capacidad

Antes de crear cualquier recurso, el propietario debe revisar en la consola OCI y guardar evidencia fechada de todos estos puntos:

1. La región de inicio de la tenancy y la forma disponible allí. Always Free aplica en la región de inicio; que Santiago sea candidata no implica que sea la región de esta cuenta.
2. Elegibilidad Always Free de la tenancy y cuota A1 libre restante, descontando otros recursos de la misma cuenta. El límite publicado de A1 es compartido: hasta 1.500 OCPU-horas y 9.000 GB-horas por mes (equivalente a 2 OCPU y 12 GB durante un mes de 31 días si no existe consumo previo).
3. Capacidad A1 disponible. Si OCI muestra “out of host capacity” o la forma no aparece, detenerse; no probar una forma pagada.
4. Cada recurso requerido (VM, boot volume, volumen de datos, dirección/red, transferencia, backups y cualquier servicio auxiliar) marcado Always Free y con **USD 0** en el estimador/confirmación de costo de la tenancy. No habilitar recursos facturados por uso.
5. Cuota de volumen suficiente para un solo volumen persistente. Dejar tamaños y política de backups escritos antes de crear.

Si un punto no se puede demostrar, no se crea la VM. Esta máquina no debe permanecer provisionada después de una ventana de prueba si eso hace consumir recursos fuera de la cuota confirmada. Fuente: [recursos OCI Always Free](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm).

**Resultado de la precomprobación actual:** bloqueada porque este entorno no puede consultar la tenancy. No se generó una estimación real y no se afirma que A1 esté disponible. La prueba local de Docker no sustituye esta puerta.

## Artefactos y stack fijados

Consultar [manifiesto de artefactos](../../deploy/oci/staging/plugins.manifest.json) para fuente, versión, licencia, compatibilidad y hash de cada archivo. La descarga automatizada valida el hash antes de guardar:

```powershell
python scripts/fetch_staging_plugins.py
```

Los artefactos se guardan bajo `deploy/oci/staging/`, excluidos de Git. Las versiones no se actualizan solas. Antes de cambiar una versión, revisar licencia y soporte declarado, obtener el artefacto, actualizar su hash y probar el rollback.

| Perfil | Plugins principales | Limitación conocida |
|---|---|---|
| `rpgskills` | AuthMe, Geyser, Floodgate, ViaVersion, LuckPerms, EssentialsX, RPGSkills 1.0.20, GriefPrevention3D y VaultUnlocked | Arranque local: Paper y plugins base cargaron, pero RPGSkills emitió errores de recetas y excepciones de tareas; bloqueado hasta corrección. ARR: evaluación privada, sin redistribuir. |
| `betonquest-eval` | El conjunto común anterior sin RPGSkills, más Citizens 2.0.44 build 4275 (distribución con módulo v26_1_R1) + BetonQuest estable 3.2.0 | Ambos cargaron en arranque y reinicio locales limpios. Falta configurar y jugar una misión; Citizens es snapshot fijado por hash. |

RPGSkills y BetonQuest nunca deben ser dueños simultáneos de la misma misión/recompensa. EssentialsX es el dueño candidato único del balance; VaultUnlocked solo expone el puente de API. Si AuthMe o Floodgate requieren ajustes, mantener el acceso directo por `/register` y `/login`; no añadir pantallas o pasos propios para el jugador.

## Arranque controlado

Solo después de resolver los críticos de Trivy, revisar las altas, superar la puerta OCI de costo cero y revisar las reglas de red:

```bash
cd deploy/oci/staging
docker compose config --quiet
docker compose up -d minecraft
docker compose logs -f minecraft
```

Para cambiar a la evaluación de misiones, detener el perfil principal y arrancar la instancia aislada:

```bash
docker compose stop minecraft
docker compose --profile betonquest-eval up -d minecraft-betonquest-eval
docker compose --profile betonquest-eval logs -f minecraft-betonquest-eval
```

En una instalación nueva del perfil alternativo, BetonQuest 3.2.0 usa por defecto un actualizador que puede descargar otra versión para instalarla al reiniciar. Después de su primer arranque, copia la configuración fijada de este repositorio al volumen y quita cualquier actualización descargada antes del siguiente reinicio:

```bash
docker cp ./config/BetonQuest/config.yml goldcraft-staging-betonquest-eval:/tmp/goldcraft-betonquest-config.yml
docker exec --user 1000 goldcraft-staging-betonquest-eval sh -lc 'mkdir -p /data/plugins/BetonQuest && cp /tmp/goldcraft-betonquest-config.yml /data/plugins/BetonQuest/config.yml && rm -f /data/plugins/update/BetonQuest-*.jar'
docker compose --profile betonquest-eval restart minecraft-betonquest-eval
docker compose --profile betonquest-eval logs --tail=200 minecraft-betonquest-eval
```

La configuración versionada deja `updater.automatic: false`; BetonQuest solo instalaría otra versión ante una acción explícita. Verifica que el reinicio cargue 3.2.0 y alcance `Done`. No montar el archivo directamente sobre `/data/plugins/BetonQuest/config.yml`: el helper de la imagen necesita escribir dentro del directorio de plugins.

Detenerlo al terminar:

```bash
docker compose --profile betonquest-eval stop minecraft-betonquest-eval
```

No usar `down -v` durante las pruebas: elimina el volumen persistente. Los perfiles usan almacenamiento separado para evitar que una evaluación borre o mezcle progreso de la otra.

## Red y acceso

Compose publica Java **TCP 25565** y Bedrock **TCP/UDP 19132**. En OCI, permitir conexiones de juego solo desde las IP de testers autorizadas y durante la ventana de prueba. Autorizar SSH únicamente desde la IP del administrador; preferir MFA y claves individuales. El firewall de la VM debe coincidir con las reglas de la VCN. No confiar en que el puerto publicado por Docker limite por sí solo el origen de clientes.

Registrar direcciones y cambios sin guardar secretos en Git. Floodgate genera datos/llaves en el volumen persistente; no copiar su clave privada al repositorio ni compartirla entre ambientes. Operadores de juego, administradores OCI y operadores del host son roles separados.

## Copia y restauración

`/data` contiene mundo, configuraciones, progreso, datos de plugins y llaves de Floodgate; perderlo rompe el staging. El primer ensayo debe detener el contenedor, hacer una copia sintética fuera del volumen, restaurarla en un volumen nuevo aislado y comprobar que Paper y los plugins recuperen su estado. Registrar tamaño, duración, checksum y resultado. No declarar backups probados hasta ejecutar este ensayo.

Antes de una actualización: detener Paper, copiar `/data`, cambiar versión/digest en el manifiesto/configuración, iniciar y revisar logs. Los volúmenes de 26.1.2 están versionados y no reutilizan el volumen sintético de la prueba 26.3. Para rollback se restaura el JAR y la copia de datos correspondientes; nunca arrancar datos migrados con una versión anterior.

## Verificaciones de fase 4

1. `docker compose config --quiet`, imagen por digest y descarga de cada artefacto con hash coincidente.
2. Arranque, parada, reinicio y persistencia del volumen; revisar logs por fallos de plugins.
3. Registro Java por `/register`, acceso posterior por `/login` y sesión. Revisar tasa de intentos, almacenamiento hash y límites AuthMe antes de invitar testers.
4. Conexión Java y Bedrock con Floodgate, separación de identidad, permisos y recorridos de jugador.
5. RPGSkills: progresión, misiones y economía. En instancia separada: Citizens/BetonQuest y su evaluación de misiones. Validar claims y evitar recompensas dobles.
6. Backup/restauración con datos ficticios; revisar permisos y secretos del volumen.
7. Medir TPS, MSPT, memoria, CPU y desconexiones. La prueba caracteriza esta VM solamente; no promete concurrencia de lanzamiento.
8. Escanear el digest de imagen con Trivy: hallazgos críticos bloquean; los altos requieren revisión y registro antes de exponer testers.

El arranque local y el escaneo Trivy sí se ejecutaron; sus resultados y limitaciones están en el [informe local](LOCAL_STAGING_VALIDATION_2026-12-15.md). El digest actual bloquea despliegue por hallazgos críticos. Aún no se ejecutaron recorridos Java/Bedrock, misiones funcionales, mediciones de rendimiento ni backup/restauración. No iniciar una VM hasta resolver el bloqueo de imagen y demostrar la puerta de costo cero. Añadir nuevas evidencias a [preparación operativa](OPERATIONS_READINESS.md), al [modelo de amenazas](../security/THREAT_MODEL.md), al [roadmap](../backlog/ROADMAP.md) y al registro de riesgos.

## Fuentes primarias

- [Always Free de OCI](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm).
- [Instalar Docker Engine en Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
- [Imagen Docker itzg: Java, arquitecturas y usuario](https://github.com/itzg/docker-minecraft-server/blob/master/docs/versions/java.md), [ejecución como usuario 1000](https://github.com/itzg/docker-minecraft-server/blob/master/docs/configuration/misc-options.md), [plugins y volúmenes](https://github.com/itzg/docker-minecraft-server/blob/master/docs/mods-and-plugins/index.md).
- [Paper builds 26.1.2](https://fill.papermc.io/v3/projects/paper/versions/26.1.2/builds), [Geyser setup y requisito de ViaVersion](https://geysermc.org/wiki/geyser/setup/?host=provider), [BetonQuest: actualizador de configuración](https://betonquest.org/2.1/Documentation/Configuration/Configuration/) y [Minecraft Usage Guidelines](https://www.minecraft.net/en-us/usage-guidelines).
