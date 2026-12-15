# Acceso y autenticación de jugadores

**Decisión para la evaluación:** staging privado con `online-mode=false` y AuthMe 6.0.1 para probar el registro habitual. Se mantiene un inicio simple con `/register`, `/login` y sesiones; no se agregan pantallas ni pasos propios. JAR, fuente y hash están en el [manifiesto](../../deploy/oci/staging/plugins.manifest.json). Todavía no se ha desplegado ni probado.

## Recorrido previsto

| Jugador | Recorrido de staging | Qué valida |
|---|---|---|
| Java sin acceso autenticado oficial | Primera conexión: `/register <contraseña> <confirmación>`; luego `/login <contraseña>` si la sesión venció | AuthMe, su almacenamiento, rate limits y protección de identidad |
| Bedrock con Floodgate | Conexión Bedrock por Geyser/Floodgate; sin cuenta Java | Compatibilidad de Floodgate con AuthMe, prefijos de identidad, comandos y sesión |
| Java autenticado oficialmente | En staging también atraviesa `online-mode=false`; no se toma la autenticación oficial como prueba de identidad | El servidor no verifica oficialmente la identidad Java en esta configuración |

La contraseña de AuthMe no es una cuenta Microsoft/Mojang y nunca se debe solicitar una contraseña de Xbox o Microsoft. La sesión permite que el flujo usual no pida contraseña en cada entrada, según expiración configurada. Revisar hash de contraseñas, límites de intentos, bloqueo/recuperación y datos sintéticos antes de invitar testers.

## Límite de esta decisión

El propietario pidió permitir el acceso de clientes Java sin copia oficial y probar AuthMe en esta fase. Eso define el alcance del staging privado, no resuelve sus implicaciones ni autoriza describir el proyecto como conforme a las reglas de Minecraft. Las [Minecraft Usage Guidelines](https://www.minecraft.net/en-us/usage-guidelines), en “Servers and hosting”, indican que el acceso a servidores se limite a personas con una copia genuina pagada. El conflicto se mantiene como riesgo explícito que debe revisarse antes de beta pública o monetización.

`online-mode=false` permite suplantar un nombre no protegido; un atacante puede intentar tomar el nombre o los datos de otro jugador. AuthMe protege las cuentas registradas con contraseña, pero no acredita quién compró el juego. Por ello:

- staging solo con testers invitados y origen restringido por reglas de red durante ventanas de prueba;
- datos de prueba sintéticos; sin compras, pagos, balances o cuentas reales;
- privilegios administrativos mínimos, contraseñas únicas y credenciales fuera de Git;
- no conectar este staging a una red proxy que confíe identidades sin configuración verificada;
- no migrar sus identidades/UUID automáticamente a una eventual ruta autenticada oficial.

Geyser + Floodgate permite probar jugadores Bedrock autenticados por su cuenta Bedrock sin exigir una compra de Java. No significa que Floodgate proporcione el juego ni que pruebe por sí solo la combinación AuthMe/Geyser.

## Verificaciones de fase 4

1. Primer registro, contraseña incorrecta/correcta, desconexión, sesión vigente y sesión expirada usando `/register` y `/login`.
2. Intentos repetidos, nombres con diferencias de mayúsculas, cuenta no registrada y nombre ya registrado; comprobar controles nativos de AuthMe.
3. Recorrido Bedrock con Floodgate: confirmar si requiere contraseña, cómo se excluye o integra sin debilitar identidad y si los nombres/prefijos chocan. No ajustar por intuición; consultar documentación del build exacto.
4. Revisar almacenamiento de contraseñas y permisos/retención de AuthMe antes de usar datos distintos de cuentas sintéticas.
5. Confirmar aislamiento de red, ausencia de SSH/RCON público y lista de testers temporal.

No se agregan FastLogin, PacketEvents ni login automático al conjunto base. Solo se reconsideran si una prueba demuestra una necesidad y se revisan dependencias y seguridad.

## Fuentes

- [AuthMe: comandos](https://github.com/AuthMe/AuthMeReloaded/blob/master/docs/commands.md), [sesiones y funciones](https://github.com/AuthMe/AuthMeReloaded/blob/master/README.md) y [publicación 6.0.1](https://modrinth.com/plugin/authme/version/fPuH4uYs).
- [Paper: `online-mode`](https://docs.papermc.io/paper/reference/server-properties/#online-mode).
- [Geyser/Floodgate: autenticación y FAQ](https://geysermc.org/wiki/geyser/faq/) y [vínculo de cuentas](https://geysermc.org/wiki/floodgate/linking/).
- [Minecraft Usage Guidelines](https://www.minecraft.net/en-us/usage-guidelines).
