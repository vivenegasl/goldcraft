# Riesgos y supuestos

**Estado:** registro cualitativo inicial; probabilidad e impacto aún no cuantificados. Los controles indicados son acciones pendientes, no mitigaciones implantadas.

| Tipo | Enunciado | Efecto posible | Tratamiento / evidencia pendiente |
|---|---|---|---|
| Supuesto del brief | A1 2 OCPU/12 GB podría servir como punto de evaluación | Capacidad o disponibilidad insuficiente | Verificar cuota/Always Free y medir carga real; no prometer concurrencia |
| Riesgo técnico | La investigación documental registra soporte declarado, no compatibilidad mutua | Fallos de arranque, pérdida de funciones o retrabajo | Consultar [matriz de compatibilidad](../architecture/PLUGIN_COMPATIBILITY_2026-12-13.md); fijar hashes y probar solo en fase 4 |
| Riesgo de protocolo | Geyser emula Java 26.3 y Paper ejecutará 26.1.2; se necesita ViaVersion en el backend | Diferencias de protocolo, funciones Bedrock incompletas o incompatibilidad entre plugins | Usar un release estable candidato de ViaVersion; probar Geyser/Floodgate/ViaVersion con recorridos reales en fase 4 y registrar limitaciones |
| Riesgo de versión | EssentialsX 2.22.0 y BetonQuest 3.2.0 declaran 26.1.2; Citizens, AuraSkills y otros solo declaran familia/rangos | Un parche o API puede diferir aunque la familia incluya el objetivo | Conservar las distinciones de la [matriz](../architecture/PLUGIN_COMPATIBILITY_2026-12-13.md); fijar artefactos y probar arranque y funciones en fase 4 |
| Riesgo de integración | VaultUnlocked es API/puente, no dueño del balance; EssentialsX es candidato de proveedor, pero no se ha definido como fuente de verdad | Compras parciales, balances inconsistentes y bloqueo de MVP | Elegir dueño del balance, contrato, persistencia y registro; probar transacciones y desconexiones en staging |
| Riesgo de dependencia | La versión upstream de GriefPrevention no declara 26.1.2; la alternativa identificada es un fork | Mantenimiento discontinuado, addons incompatibles o migración de claims | Revisar historial, datos y addons de GriefPrevention3D antes de adoptar; mantener protección como bloqueante de decisión |
| Riesgo de recursos | La alternativa sin costo de Scaffolding/Extension combina Rainbow experimental y mapeo manual | Más trabajo, conversión incompleta o diferencias Java/Bedrock | Inventariar tipos de recursos, probar cobertura en fase 4 y no escribir conversor propio antes de medir vacíos |
| Riesgo de licencias/costo | Nexo es un producto pagado y otros candidatos separan funciones base de tiers Premium | Gasto o uso fuera de términos aprobados | Verificar términos por versión; Nexo y otros pagos requieren decisión presupuestaria separada |
| Riesgo operativo | Un Paper concentra mundo y modalidades iniciales | Falla única y competencia por recursos | Límites, monitoreo, backups y recuperación antes de producción |
| Riesgo de seguridad | Integración Java/Bedrock y privilegios tienen fronteras de confianza distintas | Suplantación, abuso administrativo o acceso indebido | Modelo de amenazas, identidad canónica, mínimo privilegio y revisión de configuración |
| Riesgo económico | Tiendas y recompensas interactúan con progresión | Duplicación, fraude o inflación | Propiedad de datos, operaciones consistentes, auditoría y pruebas de concurrencia |
| Riesgo de continuidad | Backups no probados pueden ser irrecuperables | Pérdida de mundo/progresión | Política de backup y restauración ensayada, con evidencia |
| Riesgo de producto | Alcance amplio antes de validar retención | Retraso y carga operativa | MoSCoW y baseline de métricas aprobados; entrega progresiva y seguimiento por evidencia |
| Riesgo de mercado/regulatorio | Monetización y cuentas implican reglas comerciales y datos de usuarios | Cambios de diseño o cumplimiento requerido | Verificación oficial/legal antes de monetizar o recoger datos |
| Riesgo de identidad | No está definida la vinculación de identidad/progreso entre Java y Bedrock | Asociación incorrecta, suplantación o pérdida de progreso | Definir política sin asociar cuentas por nombre visible; validar proveedores y amenazas |
| Riesgo de medición | Cohortes beta pequeñas o telemetría invasiva sesgan métricas/privacidad | Decisiones erróneas o recolección excesiva | Reportar n/ventanas; declarar resultado inconcluso si la muestra es insuficiente; aprobar minimización/retención antes de instrumentar |
| Riesgo de alcance | Dependencias de economía, recompensas y mazmorra no están resueltas | Historias bloqueadas o exploits | No pasar a implementación hasta cerrar propiedad de datos, reglas de consistencia y recompensas |

## Principios de tratamiento

Secretos fuera de Git; mínimo privilegio; datos mínimos y retención definida; auditoría de transacciones económicas y acciones administrativas; recuperación verificada antes de producción. No se ha completado un análisis de amenazas ni una evaluación legal. Las prioridades MoSCoW y métricas aprobadas son objetivos de planificación, no controles implantados. La fase 2 fue documental: no hay instalación, prueba Java/Bedrock ni evidencia de capacidad OCI.
