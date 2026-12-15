# ADR-005: Staging con Docker Compose y puerta Always Free

**Estado:** aceptada por el propietario como implementación de staging; despliegue OCI pendiente de precomprobación. **Fecha:** 2026-12-15.

## Contexto

La fase 4 evalúa Paper 26.1.2/Java 25 y el stack de plugins vigente en forma repetible, con persistencia y sin ampliar la arquitectura antes de demostrar una necesidad. El destino preferido es OCI Always Free, pero cada tenancy tiene su propia región, cuota y capacidad. Esta sesión no puede consultar la tenancy.

El proyecto también requiere comparar RPGSkills con Citizens + BetonQuest sin duplicar misiones ni recompensas. Las fichas de EssentialsX 2.22.0, RPGSkills 1.0.20 y BetonQuest 3.2.0 declaran soporte 26.1.2, aunque el arranque local observó errores en RPGSkills 1.0.20. ViaVersion traduce para Geyser. La compatibilidad integrada aún debe probarse y Citizens se fija como snapshot.

## Decisión

1. Usar un contenedor `itzg/minecraft-server:java25` fijado por digest, ejecutando un JAR Paper 26.1.2 build 74 fijado por SHA-256. Seleccionar Ubuntu 24.04 ARM64 y Docker Engine/Compose en OCI.
2. Usar un proceso Paper activo, con límites de CPU/memoria y volumen Docker persistente en `/data`. No añadir Kubernetes, una base de datos separada, Velocity ni un panel.
3. Ejecutar como usuario no-root que trae la imagen. RCON y Query desactivados; publicar solo Java TCP 25565 y Bedrock TCP/UDP 19132, con reglas de red restringidas a testers y SSH al administrador.
4. Descargar JARs desde fuentes HTTPS usando versiones y hashes en el manifiesto. Mantener JARs, mundos, secretos, configuración sensible y respaldos fuera de Git.
5. Separar RPGSkills de Citizens + BetonQuest por perfil Compose y volumen. Usar BetonQuest 3.2.0 estable y Citizens 2.0.44 build 4275, distribución con módulo v26_1_R1 fijada por hash; aplicar la configuración versionada para impedir auto-descargas; si falla la carga, registrar el bloqueo y no sustituirlo por una descarga no fijada.
6. Configurar el staging privado con AuthMe `/register`, `/login` y sesiones usando `online-mode=false`, según pedido del propietario. Esto mantiene comandos usuales; no se presenta como política compatible con Minecraft ni como decisión para beta pública.
7. Crear la VM solo después de verificar en consola región de inicio, elegibilidad Always Free, cuota A1 libre, capacidad disponible y costo USD 0 de todos los recursos. Si falta cualquiera de estos puntos, detenerse sin cambiar a una forma pagada.
8. Adoptar CI con validación Compose/manifiesto y Trivy al digest de imagen. Los hallazgos críticos bloquean; los altos deben revisarse y documentarse antes de invitar testers.

## Consecuencias positivas

- Topología pequeña y visible en Git, con el mundo y datos de plugins persistentes.
- Cambios de versión auditables y artefactos re-descargables desde su fuente sin versionar binarios.
- Comparación de misiones aislada, con datos separados y menos riesgo de pagos duplicados.
- Docker Compose reproduce el staging localmente y en OCI; CI detecta errores de configuración y vulnerabilidades de imagen antes del despliegue.

## Consecuencias negativas y mitigaciones

- La imagen es mantenida por la comunidad, no por Paper/Oracle; fijar digest, revisar Trivy/changelog y actualizar con copia/rollback.
- Una VM A1 pequeña no garantiza rendimiento ni capacidad. Límites Docker y pruebas solo caracterizan esa VM.
- Volumen Docker en la VM no es backup. Ensayar copia/restauración antes de confiarle progreso.
- `online-mode=false` permite suplantar identidades y entra en tensión con las Usage Guidelines. Usar datos sintéticos y testers controlados; revisar antes de beta pública.
- Paper 26.1.2 build 74 es anterior a 26.3 y su antigüedad se revisará antes de beta. El soporte de cada plugin es declarado por separado, no una prueba de la combinación.
- No hay confirmación de que Oracle tenga capacidad Always Free en la región de esta tenancy; no crear infraestructura hasta verificar costo cero.

## Fuentes y artefactos

- [Compose de staging](../../deploy/oci/staging/compose.yaml) y [manifiesto](../../deploy/oci/staging/plugins.manifest.json).
- [Plan operativo y puerta Always Free](../ops/OCI_STAGING_PLAN.md).
- [Imagen y documentación de itzg](https://github.com/itzg/docker-minecraft-server), [instalación oficial de Docker en Ubuntu](https://docs.docker.com/engine/install/ubuntu/), [Paper](https://papermc.io/downloads/paper) y [Always Free OCI](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm).
