# ADR-006: Volver a Paper 26.1.2 para compatibilidad declarada de plugins

**Estado:** aceptada por el propietario — 2026-12-15. La compatibilidad integrada y el uso en beta siguen pendientes de pruebas.

## Contexto

ADR-004 movió la línea base de 26.1.2 a 26.3 para alinear Paper con el protocolo Java que emula Geyser. Al fijar el stack y revisar los archivos exactos, se encontró que varias piezas centrales declaran explícitamente Minecraft/Paper 26.1.2: EssentialsX 2.22.0, RPGSkills 1.0.20, BetonQuest 3.2.0, LuckPerms 5.5.95, AuthMe 6.0.1 y VaultUnlocked 2.21.0. El propietario pidió volver a 26.1.2 para maximizar la compatibilidad de plugins.

La API oficial de Paper devuelve como último build estable 26.1.2 build 74, publicado el 2026-07-06. La rama es varios meses más antigua que Paper 26.3. Paper 26.1 y posteriores requiere Java 25. Geyser emula Java 26.3 y su guía indica instalar ViaVersion en servidores que no corren esa versión.

## Decisión

1. Restaurar Minecraft Java/Paper 26.1.2 como línea base vigente, sustituyendo ADR-004. Fijar Paper build 74 con SHA-256 y Java 25.
2. Fijar RPGSkills 1.0.20 para 26.1.2 y BetonQuest estable 3.2.0. Mantener Citizens 2.0.44 build 4275, distribución que contiene el módulo `v26_1_R1`; probar misiones en perfiles y volúmenes separados.
3. Mantener EssentialsX 2.22.0 Core, AuthMe 6.0.1, LuckPerms 5.5.95, VaultUnlocked 2.21.0, GriefPrevention3D 19.3.2, Geyser 2.12.2 y Floodgate 2.2.5 conforme al manifiesto versionado.
4. Añadir ViaVersion 5.13.0 a ambos perfiles como requisito de la ruta Geyser/Bedrock hacia Paper 26.1.2. No afirmar que crossplay está validado hasta probarlo con clientes.
5. Usar volúmenes Docker nuevos y versionados para Paper 26.1.2. No abrir ni migrar un mundo iniciado en 26.3 con una versión anterior; un rollback de servidor no es rollback de datos.
6. Mantener la selección como hipótesis técnica hasta completar recorridos funcionales, persistencia, recuperación, seguridad y prueba Bedrock. Paper alcanzó `Done` localmente en ambos perfiles, pero RPGSkills presentó errores y el digest de imagen está bloqueado por Trivy; no crear VM OCI sin resolver críticos, revisar altos y demostrar región, cuota, capacidad Always Free y costo USD 0.

## Consecuencias

### Positivas

- Las versiones fijadas de varios plugins principales declaran el parche 26.1.2 en sus fichas, incluida la alternativa estable de BetonQuest. La declaración de RPGSkills no se corroboró en el arranque.
- El plugin de habilidades usa su JAR específico para 26.1.2, y las versiones exactas se pueden reproducir mediante el manifiesto y hashes.

### Costos y riesgos

- El último build estable de Paper 26.1.2 observado es del 2026-07-06. Antes de beta se debe revisar si hay fixes necesarios o si conviene aceptar otra combinación.
- ViaVersion agrega una capa de protocolo entre Geyser 26.3 y el servidor 26.1.2; debe probarse en clientes Bedrock reales.
- Citizens se fija desde un snapshot del módulo `v26_1_R1`. Un hash evita sustitución silenciosa, pero no equivale a release estable ni soporte contractual.
- Soporte declarado por separado no prueba compatibilidad entre plugins, integración AuthMe/Floodgate, rendimiento, licencias para operación comercial o calidad del pack RPGSkills.
- El arranque local en Paper 26.1.2 build 74 detectó en RPGSkills 1.0.20 66 errores de recetas duplicadas y seis excepciones posteriores (`SPAWN_PHANTOMS` y world clock). Aunque el archivo declara 26.1.2, queda bloqueado hasta corrección del proveedor y nueva prueba. Citizens 2.0.44 build 4275 y BetonQuest 3.2.0 cargaron en una prueba limpia y también tras reiniciar; la configuración versionada impidió instalar la actualización 3.3.0. No se configuró una misión, por lo que solo está comprobado el arranque.
- El escaneo Trivy 0.77.0 de la imagen ARM64 fijada halló 45 críticos y 581 altos. Los críticos bloquean el despliegue según la compuerta del proyecto; no se clasifica ninguno como falso positivo sin análisis.
- AuthMe cargó, pero `protectInventory` se desactivó al faltar PacketEvents y GeoIP al faltar datos/credenciales. Su flujo de login no se probó con clientes; evaluar controles sin complicar los comandos habituales.

## Referencias

- [Paper builds oficiales 26.1.2](https://fill.papermc.io/v3/projects/paper/versions/26.1.2/builds), [Java requerido](https://docs.papermc.io/paper/getting-started/) e [informe de prueba local](../ops/LOCAL_STAGING_VALIDATION_2026-12-15.md).
- [Geyser setup](https://geysermc.org/wiki/geyser/setup/?host=provider), [RPGSkills 1.0.20](https://modrinth.com/plugin/rpgskills/version/1.0.20), [BetonQuest 3.2.0](https://hangar.papermc.io/BetonQuest/BetonQuest/versions/3.2.0) y [ViaVersion 5.13.0](https://modrinth.com/plugin/viaversion/version/pUWEudRB).
- Versiones, fuentes y hashes exactos: [manifiesto de staging](../../deploy/oci/staging/plugins.manifest.json).
