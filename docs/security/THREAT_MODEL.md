# Modelo de amenazas inicial

**Estado:** análisis documental cualitativo; controles propuestos, no implantados. **Fecha:** 2026-12-14. **Alcance:** diseño de Survival RPG sobre Paper 26.3, Java 25 como línea base documental, clientes Java/Bedrock mediante Geyser/Floodgate, plugins candidatos del [stack esencial](../architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md), una instancia OCI y sus respaldos. ViaVersion sería condicional a soporte para otras versiones Java. No se han probado versiones ni configuración. Sitio, pagos y Discord quedan fuera hasta definir integraciones.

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
| Se habilita `online-mode=false` para admitir clientes Java sin identidad oficial y alguien reclama el nombre/inventario de otra persona o se abusa de una cuenta recién creada | Identidad, UUID, progreso, inventarios, compras y permisos quedan expuestos a suplantación; al volver a autenticación oficial pueden cambiar UUID y exigir migración de datos | Alta | No tratar `/register` de AuthMe como comprobación de propiedad de Minecraft. Mantener acceso oficial como línea base. Cualquier alternativa requiere resolver conflicto con Usage Guidelines, demostrar identidad y migración, fijar recuperación, almacenamiento seguro, rate limits y prueba de aislamiento antes de beta | Riesgo documentado; modalidad sin licencia oficial no aprobada ni configurada; ver [opciones de acceso](PLAYER_AUTHENTICATION_OPTIONS.md) |
| Una configuración confía identidad/proxy/encabezados fuera de la frontera esperada | Suplantación, evasión de autenticación o privilegios | Alta | Verificar modo de autenticación, Floodgate y configuración de forwarding desde documentación de cada versión; rechazar conexión directa no autorizada | Pendiente de staging |
| Permisos amplios o cuenta staff comprometida | Comandos destructivos, robo de datos, cambios de mundo/economía | Alta | Separar operador, administrador, moderador y soporte; mínimo privilegio, cuentas individuales y revisión de permisos | Pendiente de configuración |
| Misión, tienda o desconexión se explota para repetir una recompensa o pago | Duplicación, inflación o pérdida de saldo/objeto | Alta | Una sola fuente de balance candidata; operación idempotente, comprobación de estado y trazabilidad; probar concurrencia, errores y reintentos | Diseño pendiente; no hay ledger propio |
| Plugin, dependencia o recurso se sustituye o actualiza maliciosamente | Ejecución de código, robo de credenciales, corrupción de datos | Alta | Fuentes confiables, artefactos/versiones fijados, hash, revisión de permisos y changelog, copias antes de cambio y rollback | Pendiente de selección y fase 4 |
| Logs o copias exponen identificadores, IP, chat, credenciales o progreso | Daño a usuarios, abuso o riesgo regulatorio | Alta | Minimización, acceso limitado, retención definida, secretos separados y cifrado mediante controles nativos disponibles | Política por aprobar; controles no implantados |
| DDoS, explotación de protocolo o saturación deja el único Paper fuera de servicio | Interrupción del mundo compartido | Media/Alta | Exponer solo puertos necesarios, aplicar mitigaciones del proveedor, límites de recursos y monitoreo; documentar aceptación del punto único de falla | Capacidad y protección pendientes |
| Borrado, corrupción o fallo de disco/región inutiliza las copias | Pérdida de mundo y progreso | Alta | Copias consistentes, permisos separados, límites de retención y restauración aislada con checksum | Plan propuesto; restauración no ensayada |
| Sobrecosto, cuota agotada o falta de capacidad Always Free impide mantener staging | Staging/servicio interrumpido o gasto no previsto | Media | Ver cuotas de la tenancy, alertas/límites de presupuesto y no provisionar recursos pagados sin aprobar un tope | Pendiente; sin tenancy validada |

Las prioridades son juicio inicial, no puntuaciones de riesgo. Deben revisarse al fijar integraciones, datos y configuración. Dueño de los riesgos y aceptación residual: propietario del proyecto, aún sin asignar formalmente.

## Verificaciones de seguridad para fase 4

1. Comprobar que Java autenticado y Bedrock mediante Floodgate pueden entrar sin un paso de registro/contraseña de Goldcraft. Si se habilita el vínculo nativo, probar cuenta controlada, código inválido/repetido, revocación, uso simultáneo y recuperación del progreso esperado. No probar acceso Java sin licencia oficial hasta que se resuelva explícitamente la puerta de política y producto.
2. Probar cuentas Java/Bedrock en el recorrido Geyser/Floodgate/Paper 26.3, incluyendo conexión directa donde deba rechazarse. No exigir AuthMe ni contraseña propia para el ingreso ordinario.
3. Revisar que moderador y soporte no puedan ejecutar operaciones administrativas fuera de su rol; registrar concesión y revocación.
4. Forzar reintento/desconexión y compras/recompensas concurrentes; verificar que cada entrega se aplica una vez y que saldo/objeto se reconcilian.
5. Verificar puertos, acceso a SSH/RCON/almacenamiento, permisos de secretos y ausencia de secretos o PII real en logs de prueba.
6. Restaurar una copia sintética aislada, comprobar integridad y medir RPO/RTO observado.
7. Registrar artefactos, versiones, hashes, configuración, evidencia y limitaciones; los resultados no se presuponen.

## Referencias

- [SAD](../architecture/SAD.md), [riesgos y supuestos](RISKS_AND_ASSUMPTIONS.md), [preparación operativa](../ops/OPERATIONS_READINESS.md) y [plan de staging OCI](../ops/OCI_STAGING_PLAN.md).
- [Revisión del inventario de plugins de referencia](../architecture/FRIEND_SERVER_PLUGIN_REVIEW_2026-12-14.md).
- [Floodgate: comandos y enlace de cuentas](https://geysermc.org/wiki/floodgate/linking/).
