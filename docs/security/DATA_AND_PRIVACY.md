# Datos y privacidad

**Estado:** inventario preliminar para diseño; no es política pública ni opinión legal. **Fecha de revisión normativa:** 2026-12-13. No se ha desplegado telemetría ni se han recolectado datos mediante este proyecto.

## Marco chileno y criterio de revisión

La BCN identifica la versión de la Ley 19.628 con última modificación de 2023 como vigente hasta el 30 de noviembre de 2026; sus modificaciones posteriores por la Ley 21.719 son de vigencia diferida. La Ley 21.855 fijó la entrada en vigor de dichas modificaciones para el **15 de octubre de 2027**. Por tanto, al 2026-12-13, el marco aplicable parte de la versión anterior de la Ley 19.628 y no se debe describir la reforma de la Ley 21.719 como ya vigente. La aplicación concreta, normas relacionadas, contratos y transferencias requiere asesoría profesional. [Ley 19.628, versión vigente hasta 2026-11-30](https://www.bcn.cl/leychile/navegar?idNorma=141599&idVersion=2026-11-30), [Ley 21.719, artículo primero transitorio actualizado](https://www.bcn.cl/leychile/navegar?idNorma=1209272), [Ley 21.855, que fija la fecha de vigencia](https://nuevo.leychile.cl/navegar?idNorma=1230520&idParte=10619184&idVersion=2026-11-23).

La reforma futura contiene principios de finalidad, proporcionalidad, conservación limitada, seguridad, transparencia y derechos de titulares, además de reglas para niñas, niños y adolescentes. Se usa como referencia de preparación, no como dictamen de obligaciones actuales. Antes de beta pública, monetización o recolección real, revisar el diseño con profesional competente y actualizar este análisis contra la normativa entonces vigente.

## Inventario candidato

No significa que todos estos datos se recolectarán. Los identificadores de cuenta, IP y datos vinculables deben tratarse como personales o seudónimos, no como anónimos.

| Categoría candidata | Finalidad que podría justificarla | Origen y acceso previsto | Conservación / fundamento |
|---|---|---|---|
| UUID Java y XUID Bedrock | Inicio de sesión, permisos, continuidad de progreso y soporte | Protocolo/plugin; acceso restringido a sistema y soporte autorizado | Plazo por definir; vínculo entre cuentas optativo y revocable. Fundamento y necesidad por validar |
| IP, hora, protocolo y resultado de conexión | Seguridad, diagnóstico y límites de abuso | Capa de red/servidor; solo operadores con necesidad | Retención mínima por definir; revisar logs y proveedor |
| Inventario, claims, progreso, estado de misiones y personaje | Prestar el servicio de juego y recuperar continuidad | Plugins seleccionados; operadores solo para soporte autorizado | Mientras sea necesario para jugar/recuperar; borrado y consecuencias en juego por definir |
| Saldo, compra, recompensa y cambios administrativos | Ejecutar economía y resolver disputas/fraude | Plugin de economía y auditoría; privilegios restringidos | Plazo y alcance por definir; no crear doble registro sin una brecha demostrada |
| Chat, reportes y moderación | Investigar un reporte concreto y proteger convivencia | Solo capturar lo necesario para el reporte; moderación restringida | No archivar todo el chat por defecto; plazo y canal de solicitud pendientes |
| Métricas de actividad y estabilidad | Medir objetivos MVP y operar el servidor | Contadores agregados preferidos; acceso técnico limitado | Agregar o anonimizar cuando sea posible; no usar telemetría individual excesiva |
| Solicitudes de soporte | Resolver el caso informado por el usuario | Canal de soporte por decidir; solo personal asignado | Eliminar al cerrar el caso cuando no exista necesidad de conservarlo |

Para cada campo que llegue a implementación se debe registrar finalidad, fuente, responsable, base jurídica a revisar, proveedor/país de almacenamiento, destinatarios, acceso, retención, eliminación y mecanismo para solicitudes de titulares. No pedir fecha de nacimiento, correo, nombre real ni otros identificadores civiles por defecto. Nunca usar nombres visibles de Minecraft como prueba de identidad.

## Menores y solicitudes de titulares

Se asume que podrían participar menores; no se ha aprobado una edad mínima ni un proceso de autorización de representantes. Antes de beta pública se debe proponer y revisar una política de edad, consentimiento/representación y moderación acorde a público y normativa aplicable. Evitar recolectar fecha de nacimiento para resolverlo salvo necesidad jurídica demostrada y aprobación expresa.

Preparar un canal de contacto y un procedimiento verificable para acceso, corrección, eliminación, oposición u otras solicitudes que correspondan. No publicar promesas de plazo, base jurídica ni derecho específico hasta validar la norma vigente y el procedimiento aplicable.

## Datos de staging y controles propuestos

- Usar cuentas sintéticas y progreso ficticio; no cargar copias de producción ni datos reales de usuarios.
- Desactivar el chat persistente salvo que una prueba específica lo requiera; para incidentes usar muestras acotadas, acceso restringido y retención temporal.
- Restringir logs y respaldos a operadores autorizados, registrar accesos administrativos y no escribir credenciales en configuración versionada.
- Definir borrado de datos y cuentas sin comprometer integridad mínima de mundo/economía; documentar excepciones revisadas legalmente.
- Determinar encargados, términos de servicio, transferencias internacionales y responsabilidades con OCI/servicios comunitarios antes de beta.

## Decisiones pendientes

Inventario real por plugin; responsable del tratamiento; base jurídica por finalidad; retención por conjunto de datos; canal de titulares y soporte; edad mínima y tratamiento de datos de menores; uso/retención de chat; ubicación, transferencias y acuerdos de proveedores; proceso de eliminación; revisión legal previa a beta pública. Véase el [registro de decisiones](../adr/DECISIONS.md).
