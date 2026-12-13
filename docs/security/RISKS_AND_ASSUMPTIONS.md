# Riesgos y supuestos

**Estado:** registro cualitativo inicial; probabilidad e impacto aún no cuantificados. Los controles indicados son acciones pendientes, no mitigaciones implantadas.

| Tipo | Enunciado | Efecto posible | Tratamiento / evidencia pendiente |
|---|---|---|---|
| Supuesto del brief | A1 2 OCPU/12 GB podría servir como punto de evaluación | Capacidad o disponibilidad insuficiente | Verificar cuota/Always Free y medir carga real; no prometer concurrencia |
| Riesgo técnico | Plugins y pipeline de recursos podrían no ser compatibles en versiones elegidas | Crossplay degradado, fallos o retrabajo | Matriz oficial de versiones/licencias y pruebas reales Java/Bedrock |
| Riesgo operativo | Un Paper concentra mundo y modalidades iniciales | Falla única y competencia por recursos | Límites, monitoreo, backups y recuperación antes de producción |
| Riesgo de seguridad | Integración Java/Bedrock y privilegios tienen fronteras de confianza distintas | Suplantación, abuso administrativo o acceso indebido | Modelo de amenazas, identidad canónica, mínimo privilegio y revisión de configuración |
| Riesgo económico | Tiendas y recompensas interactúan con progresión | Duplicación, fraude o inflación | Propiedad de datos, operaciones consistentes, auditoría y pruebas de concurrencia |
| Riesgo de continuidad | Backups no probados pueden ser irrecuperables | Pérdida de mundo/progresión | Política de backup y restauración ensayada, con evidencia |
| Riesgo de producto | Alcance amplio antes de validar retención | Retraso y carga operativa | MoSCoW, entrega progresiva y métricas acordadas |
| Riesgo de mercado/regulatorio | Monetización y cuentas implican reglas comerciales y datos de usuarios | Cambios de diseño o cumplimiento requerido | Verificación oficial/legal antes de monetizar o recoger datos |
| Riesgo de identidad | No está definida la vinculación de identidad/progreso entre Java y Bedrock | Asociación incorrecta, suplantación o pérdida de progreso | Definir política sin asociar cuentas por nombre visible; validar proveedores y amenazas |
| Riesgo de medición | Cohortes beta pequeñas o telemetría invasiva sesgan métricas/privacidad | Decisiones erróneas o recolección excesiva | Reportar n/ventanas; declarar resultado inconcluso si la muestra es insuficiente; aprobar minimización/retención antes de instrumentar |
| Riesgo de alcance | Dependencias de economía, recompensas y mazmorra no están resueltas | Historias bloqueadas o exploits | No pasar a implementación hasta cerrar propiedad de datos, reglas de consistencia y recompensas |

## Principios de tratamiento

Secretos fuera de Git; mínimo privilegio; datos mínimos y retención definida; auditoría de transacciones económicas y acciones administrativas; recuperación verificada antes de producción. No se ha completado un análisis de amenazas ni una evaluación legal. Las prioridades MoSCoW y métricas de fase 1 son propuestas, no controles implantados.
