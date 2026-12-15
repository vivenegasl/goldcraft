# Preparación operativa y seguridad

**Estado al 2026-12-15:** prueba local de arranque completada en ambos perfiles, pero sin tenancy verificada ni despliegue OCI. RPGSkills presentó errores. Trivy encontró vulnerabilidades críticas en la imagen ARM64 y bloquea despliegue/invitación de testers. Los controles del host/VCN y las pruebas de cliente siguen pendientes. Ver el [informe local](LOCAL_STAGING_VALIDATION_2026-12-15.md).

## Roles y acceso

| Rol propuesto | Alcance | Límites |
|---|---|---|
| Propietario | Aprueba gasto, decisiones de producto, accesos y aceptación de riesgo | Cuenta individual protegida; no operar a diario con privilegios raíz |
| Operador | Servicio, actualizaciones, copias, restauración y respuesta técnica | Acceso nominativo, temporal cuando sea posible, registrar cambios |
| Moderador | Casos de convivencia y herramientas de juego expresamente delegadas | Sin SSH, OCI IAM, consola, economía administrativa ni acceso general a datos |
| Soporte | Casos que requieren consulta limitada de datos de juego | Sin comandos destructivos ni acceso directo a credenciales |
| Cuenta de servicio/plugin | Solo API, archivos o permisos que la función necesite | No reutilizar credenciales humanas; no conceder OP por conveniencia |

OCI IAM (cuenta cloud), SSH al sistema operativo y permisos del juego (LuckPerms) son capas separadas. Usar identidades individuales, mínimo privilegio, MFA cloud y revisión/revocación al cambiar roles. El Compose apaga RCON y Query. SSH se limita a la IP del administrador; no abrir consola de administración ni RCON a Internet.

## Red y secretos

- Compose publica Java **TCP 25565** y Bedrock **TCP/UDP 19132**. En la VCN/host limitar el origen a la lista de testers durante ventanas acordadas; validar los protocolos con Geyser/Floodgate.
- La VM objetivo es Ubuntu 24.04 ARM64; Docker Compose ejecuta una sola instancia Paper con límites de recursos. La imagen Minecraft corre como UID 1000 por defecto. Los JARs se montan en solo lectura y los datos viven en un volumen Docker `/data`.
- El staging usa `online-mode=false` y AuthMe `/register`/`/login` por decisión del propietario. Solo testers invitados y datos sintéticos; riesgo de suplantación y conflicto con Usage Guidelines registrados. No promover esta configuración automáticamente a beta pública.
- Mantener base de datos y APIs administrativas fuera de subred pública; limitar conexiones entre componentes y validar firewall de host/VCN.
- No guardar claves, tokens, contraseñas o secretos en Git, imágenes, logs o canales de soporte. Rotación y respuesta ante exposición deben documentarse.
- OCI Vault es una opción nativa para secretos/llaves si la tenancy, límites y costos lo permiten; Always Free publica hasta 150 secretos y llaves de software sin costo. Verificar cuota/eligibilidad en consola antes de decidir. No construir un gestor propio.
- Preferir cifrado TLS en conexiones compatibles y cifrado de volúmenes/copias provisto por plataforma. Registrar cualquier salto que no soporte TLS y limitarlo a una red privada; no diseñar criptografía propia.

## Auditoría y monitoreo mínimo

Reutilizar logs nativos de Paper/plugins y auditoría OCI. Revisar eventos de acceso administrativo, cambios de permisos, balance/recompensas, errores de login, reinicios y restauración. No añadir una pila de observabilidad propia sin necesidad demostrada. Propuesta inicial: métricas de CPU, memoria, disco, TPS/MSPT, reinicios, errores, disponibilidad TCP/UDP, éxito de backup y anomalías de transacciones; usar OCI Monitoring y spark incluido en Paper si la versión candidata lo confirma.

Las métricas deben minimizar datos personales y contar con retención, acceso y motivo definidos. La disponibilidad beta de 99% en las métricas aprobadas es un umbral de evaluación, no SLA, guardia 24/7 ni garantía operativa. Definir persona de contacto, severidades, contención, comunicación, rollback y revisión posterior antes de beta.

## Copias, recuperación y actualización

El volumen `/data` guarda mundo, configuración generada, datos de plugins y llaves Floodgate. Los JARs se pueden volver a descargar desde el manifiesto fijado. Favorecer una copia coherente con el servidor detenido. Cifrar copias y limitar quién puede borrarlas. Un volumen Docker no sustituye un backup ni un snapshot garantiza consistencia de aplicación.

Propuesta para discusión: copia diaria y antes de cambios, retener 7 diarias y 4 semanales **solo si** costo, tamaño y cuota real lo permiten. Always Free documenta 200 GB combinados de boot/block y cinco backups de volumen en la región de inicio; eso no basta por sí solo para la retención propuesta. Un destino de objetos u otra región puede tener costos y requisitos de privacidad adicionales.

| Objetivo propuesto | Valor candidato | Condición |
|---|---:|---|
| RPO (pérdida máxima de datos) | ≤24 horas | Backup diario completo/consistente y comprobación de éxito |
| RTO (tiempo de recuperación) | ≤8 horas | Restauración manual documentada, recursos disponibles y ensayo exitoso |

Son metas candidatas para el MVP, no objetivos aprobados ni garantías. Medir primero el tamaño, costo y duración de backup/restauración. Más frecuencia requerirá más copias/costo y evaluación de complejidad. Probar restauración aislada en fase 4, registrar tiempo, integridad y brechas, y obtener aprobación antes de usar estos valores como compromiso.

Las actualizaciones de Paper/plugins requieren cambiar manifiesto/digest, hash, copia previa, ensayo en staging, ventana de cambio, reversión y responsable. No actualizar automáticamente plugins de producción. En BetonQuest, aplicar la configuración fijada tras el primer arranque para que el actualizador no cambie la versión anclada; el [runbook de OCI](OCI_STAGING_PLAN.md) detalla el procedimiento y la puerta de costo cero.

## Incidentes y continuidad

Flujo propuesto: detectar y registrar → limitar impacto (bloquear acceso/credencial o detener plugin/servicio) → preservar evidencia mínima → recuperar desde copia verificada o rollback → informar a propietario y afectados según política aplicable → analizar causa y actualizar controles. Definir contactos, suplencia, canales y criterios de comunicación antes de beta. Santiago tiene un solo availability domain; para MVP se debe aceptar explícitamente esa falla común o no lanzar con ese nivel de dependencia. Copia cifrada fuera de región puede ayudar a recuperación, pero no crea alta disponibilidad y requiere decisión de costo/privacidad.

## Puertas antes de lanzamiento

- Propietario aprueba identidad, economía, política de datos/menores, retención, roles, tope de gasto y metas RPO/RTO.
- Responsable y suplencia para operaciones, incidentes y solicitudes de titulares.
- Revisión legal pertinente antes de beta pública; no equivale a dictamen legal este documento.
- Staging aislado sin datos reales, red revisada, artefactos fijados y pruebas de acceso, crossplay, idempotencia y restauración completadas.
- Evidencia de capacidad/costo y riesgos residuales aceptados, con procedimientos de reversión y recuperación.
