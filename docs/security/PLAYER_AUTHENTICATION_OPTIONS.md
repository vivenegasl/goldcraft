# Opciones de acceso y autenticación de jugadores

**Estado:** investigación documental inicial; no se ha configurado ni probado en Goldcraft. Este documento separa el acceso Bedrock sin cuenta Java del acceso Java sin autenticación oficial.

## Respuesta corta

Sí. **AuthMeReloaded** incluye los comandos habituales `/register <contraseña> <confirmación>` y `/login <contraseña>`. También tiene inicio de sesión por sesión para no pedir contraseña en cada conexión. Es una función distinta de la autenticación de Minecraft: por sí sola no comprueba que una persona haya comprado el juego.

## Tres situaciones diferentes

| Quién quiere entrar | Camino posible | ¿Necesita una cuenta Java? |
|---|---|---:|
| Jugador Java con Minecraft oficial | Paper con `online-mode=true`; la autenticación oficial de Minecraft comprueba la cuenta. | Sí, Minecraft Java. |
| Jugador Bedrock con Minecraft oficial | Geyser + Floodgate; Floodgate permite entrar al servidor Java sin comprar Java Edition. | No; necesita su acceso Bedrock/Xbox válido y una copia de Bedrock. |
| Cliente Java sin una cuenta/licencia oficial de Minecraft | Técnicamente requeriría `online-mode=false` más un registro como AuthMe; el servidor dejaría de verificar las cuentas Java con el servicio oficial. | No, pero presenta el conflicto descrito abajo. |

El segundo caso suele ser lo que una familia quiere decir cuando “no tiene Minecraft Java”: si compró Minecraft Bedrock, puede usar Bedrock con Geyser/Floodgate sin adquirir una segunda edición Java. Esto **no** significa que Floodgate proporcione una copia gratuita del juego ni que permita entrar con un cliente Bedrock no autenticado.

## Qué cambia si Java usa `/register`

Paper documenta que `online-mode=true` consulta el sistema de cuentas de Minecraft y no permite conectar clientes Java sin cuenta oficial. El modo `online-mode=false` desactiva esa comprobación. AuthMe puede entonces proteger nombres con una contraseña propia:

1. Primera entrada: `/register <contraseña> <confirmación>`.
2. Próximas entradas: `/login <contraseña>` si la sesión guardada expiró.
3. AuthMe también documenta una opción que verifica una cuenta legítima de Minecraft y evita la contraseña para esa cuenta. En conexión directa requiere PacketEvents; añade otra pieza al stack.

Esto puede hacer el ingreso conocido y relativamente fluido, pero cambia la seguridad de identidad de todo el acceso Java. Un nombre escrito por el cliente deja de ser prueba de identidad; AuthMe ayuda a proteger cuentas ya registradas, pero no convierte una cuenta sin licencia en una cuenta verificada por Minecraft. Las contraseñas, recuperación, intentos repetidos, registros y asociación de progreso tendrían que diseñarse y probarse. Evitar que dos ediciones o dos personas usen nombres iguales también requiere configuración y pruebas específicas con Floodgate.

## Compatibilidad que todavía no está confirmada

- El JAR de AuthMe 6.0.1 mostrado en el servidor de referencia (`AuthMe-6.0.1-Spigot-1.21.jar`) corresponde a un artefacto cuya publicación consultada lista versiones hasta **26.2**, no 26.3. No se debe asumir que funcionará en Goldcraft 26.3 sin obtener un build que declare esa versión y probarlo.
- Floodgate y AuthMe deben probarse juntos en el modo elegido. El soporte opcional de inicio automático para Floodgate no se toma como disponible ni seguro hasta verificar una publicación estable y el recorrido de identidad.
- FastLogin anuncia una integración de Floodgate experimental y advierte de posibles accesos no autorizados por conflictos de nombres. No se recomienda añadirlo por defecto.
- Ninguno de estos plugins está instalado en Goldcraft. La compatibilidad del artefacto exacto y del conjunto queda para la fase 4 en staging, si el modelo de acceso sigue siendo viable.

## Restricción para un servidor público

Las [Minecraft Usage Guidelines oficiales](https://www.minecraft.net/en-us/usage-guidelines), sección “Servers and hosting”, indican que el acceso al servidor debe darse solo a usuarios con una copia genuina pagada de Minecraft. Por ello, habilitar clientes Java sin licencia oficial entra en conflicto con esa regla del proveedor y además con la naturaleza comercial prevista para Goldcraft. Este documento no convierte el deseo de admitirlos en una decisión aprobada.

**Camino recomendado para el producto:** conservar `online-mode=true` para Java y usar Geyser + Floodgate para Bedrock con cuenta Bedrock válida. Si se quiere admitir a personas que no tienen Java pero sí Bedrock, eso satisface ese caso sin añadir AuthMe ni una contraseña de Goldcraft. No activar acceso Java sin licencia oficial sin resolver antes el conflicto con las reglas de Minecraft.

## Puertas antes de cualquier implementación de login

1. Confirmar exactamente qué significa “no tiene Minecraft original”: no tener **Java** pero sí Bedrock comprado, o no tener una copia pagada de Minecraft.
2. Fijar una política de acceso compatible con las Usage Guidelines y revisar condiciones comerciales aplicables.
3. Mantener una decisión explícita de autenticación, identidad Java/Bedrock, recuperación de cuenta y migración de progreso antes de beta.
4. Solo si el acceso con contraseña continúa siendo necesario y compatible con la política aprobada: revisar build, dependencias, licencia y seguridad de AuthMe; probar registro, login, sesión, recuperación, Floodgate, nombres en conflicto, permisos, restricciones pre-login y persistencia en staging.
5. No guardar contraseñas en texto plano ni pedir contraseñas de Microsoft/Mojang/Xbox. Para cualquier eventual base de contraseña propia, revisar algoritmo de hash, acceso y backup de la base, recuperación y tratamiento de datos.

## Fuentes consultadas

- [Comandos oficiales de AuthMeReloaded](https://github.com/AuthMe/AuthMeReloaded/blob/master/docs/commands.md) y [funciones y sesiones](https://github.com/AuthMe/AuthMeReloaded/blob/master/README.md).
- [Publicación de AuthMe 6.0.1 y versiones declaradas](https://dev.curseforge.com/projects/authme-reloaded/files/8803550).
- [Premium bypass de AuthMe y requisitos](https://github.com/AuthMe/AuthMeReloaded/blob/master/docs/premium.md).
- [Propiedad `online-mode` de Paper](https://docs.papermc.io/paper/reference/server-properties/#online-mode).
- [Autenticación Geyser](https://github.com/GeyserMC/GeyserWiki/blob/master/_docs/geyser/understanding-the-config.md) y [FAQ de Geyser/Floodgate](https://geysermc.org/wiki/geyser/faq/).
- [Minecraft Usage Guidelines](https://www.minecraft.net/en-us/usage-guidelines).
