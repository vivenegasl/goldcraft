# Riesgos y supuestos iniciales

**Estado:** registro preliminar; evaluación cualitativa, sin probabilidad/impacto cuantificados.

| Tipo | Enunciado | Efecto posible | Tratamiento / evidencia pendiente |
|---|---|---|---|
| Supuesto del brief | A1 2 OCPU/12 GB podría servir como punto de evaluación | Capacidad o disponibilidad insuficiente | Verificar cuota/Always Free y medir carga real; no prometer concurrencia |
| Riesgo técnico | Plugins y pipeline de recursos podrían no ser compatibles en versiones elegidas | Crossplay degradado, fallos o retrabajo | Matriz oficial de versiones/licencias y pruebas reales Java/Bedrock |
| Riesgo operativo | Un Paper concentra mundo y modalidades iniciales | Falla única y competencia por recursos | Límites, monitoreo, backups y plan de recuperación antes de producción |
| Riesgo de seguridad | Integración Java/Bedrock y privilegios tienen fronteras de confianza distintas | Suplantación, abuso administrativo o acceso indebido | Modelo de amenazas, identidad canónica, mínimo privilegio y revisión de configuración |
| Riesgo económico | Tiendas y recompensas interactúan con progresión | Duplicación, fraude o inflación | Operaciones atómicas/idempotentes, auditoría y pruebas de concurrencia |
| Riesgo de continuidad | Backups no probados pueden ser irrecuperables | Pérdida de mundo/progresión | Política de backup y restauración ensayada, con evidencia |
| Riesgo de producto | Alcance amplio antes de validar retención | Retraso y carga operativa | Lanzamiento progresivo; medir retención, concurrencia y estabilidad |
| Riesgo de mercado/regulatorio | Monetización/cuentas implican reglas comerciales y datos de usuarios | Cambios de diseño o cumplimiento requerido | Verificación legal y de reglas oficiales antes de monetizar/recopilar datos |

## Principios de tratamiento
Secretos fuera de Git; mínimo privilegio; datos mínimos y retención definida; auditoría de transacciones económicas y acciones administrativas; restauración verificada. No se han hecho todavía análisis de amenazas ni evaluaciones legales.
