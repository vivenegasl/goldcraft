# Modelo de amenazas inicial

**Estado:** análisis cualitativo actualizado con arranque local, sin ejecución OCI ni tenancy configurada. Trivy detectó 45 críticos y 581 altos en la imagen fijada; el despliegue queda bloqueado. AuthMe inició, pero `protectInventory` se desactivó por falta de PacketEvents y GeoIP por falta de datos/credenciales. **Fecha:** 2026-12-15. **Alcance:** Paper 26.1.2/Java 25, Java y Bedrock con Geyser/Floodgate/ViaVersion, perfiles separados de staging y persistencia Docker. Sitio, pagos y Discord quedan fuera. Ver [informe local](../ops/LOCAL_STAGING_VALIDATION_2026-12-15.md).

Este modelo sirve para priorizar controles antes de staging. No es auditoría ni certificación de seguridad. Se reutilizarán capacidades existentes; no se propone criptografía, economía paralela ni infraestructura propia sin una brecha demostrada.

## Activos y límites de confianza

- Cuentas/UUID Java, XUID Bedrock y cualquier vínculo entre ellos.
- Mundo, inventario, claims, progreso, misiones, compras y balances.
- Permisos, cuentas y credenciales de operadores; credenciales OCI y secretos de plugins.
- Logs de juego, moderación, administración, seguridad y respaldos.
- Fronteras: cliente ↔ Geyser/Paper; plugins ↔ APIs/eventos; operador ↔ consola/RCON/SSH; Paper ↔ almacenamiento; OCI ↔ Internet y copias externas.

## Amenazas y tratamiento propuesto

| Escenario | Activo / efecto | Prioridad inicial | Control propuesto para diseñar o verificar | Estado |
|---|---|---:|---|---|
| Un atacante vincula una cuenta que no controla, repite un código o suplanta una identidad Bedrock | UUID/XUID, progreso, objetos y compras quedan asociados a la persona incorrecta | Alta | Mantener el ingreso normal simple. En la ruta prevista, Paper verifica Java en `online-mode=true` y Floodgate autentica Bedrock. Si compartir progreso se aprueba, preferir el vínculo optativo de Floodgate (`/linkaccount` + código; `/unlinkaccount`), explicado antes de confirmar; nunca asociar por nombre visible ni construir un flujo propio sin necesidad demostrada | Vínculo y protocolo aún pendientes de decisión y prueba |
| Se habilita `online-mode=false` para el staging solicitado y alguien registra el nombre o contraseña de otra persona | Identidad, inventario, progreso y permisos pueden suplantarse; UUID puede cambiar en una futura migración | Alta | Limitar por IP a testers invitados y ventanas, usar datos sintéticos y privilegios mínimos; probar protección de nombres, almacenamiento AuthMe y límites de intentos. No migrar identidades automáticamente. Mantener explícito el conflicto con Usage Guidelines antes de beta pública | Decisión aplicada al Compose; no desplegada ni probada. Ver [opciones de acceso](PLAYER_AUTHENTICATION_OPTIONS.md) |
| Una configuración confía identidad/proxy/encabezados fuera de la frontera esperada | Suplantación, evasión de autenticación o privilegios | Alta | Verificar modo de autenticación, Floodgate y configuración de forwarding desde documentación de cada versión; rechazar conexión directa no autorizada | Pendiente de staging |
| Permisos amplios o cuenta staff comprometida | Comandos destructivos, robo de datos, cambios de mundo/economía | Alta | Separar operador, administrador, moderador y soporte; mínimo privilegio, cuentas individuales y revisión de permisos | Pendiente de configuración |
| Misión, tienda o desconexión se explota para repetir una recompensa o pago | Duplicación, inflación o pérdida de saldo/objeto | Alta | Una sola fuente de balance candidata; operación idempotente, comprobación de estado y trazabilidad; probar concurrencia, errores y reintentos | Diseño pendiente; no hay ledger propio |
| Plugin, dependencia o imagen se sustituye o actualiza maliciosamente | Ejecución de código, robo de credenciales, corrupción de datos | Alta | Fuentes HTTPS, versiones y hashes de JAR fijados, imagen Docker por digest, escaneo Trivy, revisión de permisos/cambios, copia y rollback | Hashes y arranque verificados localmente. El digest ARM64 tiene 45 críticos/581 altos; bloqueado sin desplegar hasta corregir y revisar. |
| Se usa AuthMe sin protección de inventario durante login o sin controles GeoIP esperados | Robo de inventario previo a login o protección antiabuso menor de la esperada | Alta | Mantener comandos de acceso usuales; revisar inventario pre-login y tasa de intentos. Añadir PacketEvents solo si justifica la dependencia, o cambiar configuración antes de testers. GeoIP no se considera activo sin datos/credenciales | AuthMe carga localmente, pero reporta `protectInventory` desactivado sin PacketEvents y GeoIP desactivado; comportamiento de cliente no probado |
| Logs o copias exponen identificadores, IP, chat, credenciales o progreso | Daño a usuarios, abuso o riesgo regulatorio | Alta | Minimización, acceso limitado, retención definida, secretos separados y cifrado mediante controles nativos disponibles | Política por aprobar; controles no implantados |
| DDoS, explotación de protocolo o saturación deja el único Paper fuera de servicio | Interrupción del mundo compartido | Media/Alta | Exponer solo puertos necesarios, aplicar mitigaciones del proveedor, límites de recursos y monitoreo; documentar aceptación del punto único de falla | Capacidad y protección pendientes |
| Error de Docker o acceso indebido al volumen expone o borra `/data` | Mundo, configuración, datos AuthMe/Floodgate y progreso perdidos | Alta | Proceso Minecraft no-root, montaje persistente, SSH restringido, RCON apagado, copia fuera del volumen y restauración sintética ensayada | Compose preparado; permisos OCI, copia y restauración pendientes |
| Borrado, corrupción o fallo de disco/región inutiliza las copias | Pérdida de mundo y progreso | Alta | Copias consistentes, permisos separados, límites de retención y restauración aislada con checksum | Plan propuesto; restauración no ensayada |
| Sobrecosto, cuota agotada o falta de capacidad Always Free impide mantener staging | Staging/servicio interrumpido o gasto no previsto | Media | Ver cuotas de la tenancy, alertas/límites de presupuesto y no provisionar recursos pagados sin aprobar un tope | Pendiente; sin tenancy validada |

Las prioridades son juicio inicial, no puntuaciones de riesgo. Deben revisarse al fijar integraciones, datos y configuración. Dueño de los riesgos y aceptación residual: propietario del proyecto, aún sin asignar formalmente.

## Verificaciones de seguridad para fase 4

1. Con testers sintéticos, probar `/register`, `/login`, sesión, contraseña incorrecta, reintentos y recuperación AuthMe. Mantener simples los comandos de inicio.
2. Probar Java y Bedrock con Geyser/Floodgate/ViaVersion/Paper 26.1.2; comprobar nombres, aislamiento de identidad y si AuthMe requiere ajuste. El nombre visible no prueba identidad.
3. Revisar que moderador y soporte no puedan ejecutar operaciones administrativas fuera de su rol; registrar concesión y revocación.
4. Forzar reintento/desconexión y compras/recompensas concurrentes; verificar que cada entrega se aplica una vez y que saldo/objeto se reconcilian.
5. Verificar origen limitado a testers, SSH solo al administrador y RCON inaccesible; revisar el volumen y que Git/logs no contengan secretos o datos reales.
6. Restaurar una copia sintética aislada, comprobar integridad y medir el tiempo; no afirmar RPO/RTO hasta observarlo.
7. Resolver críticos y revisar altos de Trivy antes de desplegar o invitar testers. No provisionar sin evidencia Always Free/USD 0. Registrar artefactos, versiones, hashes, configuración, resultados y límites.

## Referencias

- [SAD](../architecture/SAD.md), [riesgos y supuestos](RISKS_AND_ASSUMPTIONS.md), [preparación operativa](../ops/OPERATIONS_READINESS.md) y [plan de staging OCI](../ops/OCI_STAGING_PLAN.md).
- [Revisión del inventario de plugins de referencia](../architecture/FRIEND_SERVER_PLUGIN_REVIEW_2026-12-14.md).
- [Floodgate: comandos y enlace de cuentas](https://geysermc.org/wiki/floodgate/linking/).
