# ADR-003: Alternativa sin costo para Scaffolding/Extension

**Estado:** Aceptada por el propietario — 2026-12-13

## Contexto

El brief planteaba Scaffolding y ScaffoldingExtension para convertir recursos Nexo a Bedrock. La página del proveedor muestra Scaffolding v1.2.1 a €39,99, y requiere Nexo 1.26+ y Geyser 2.11.0-SNAPSHOT+. El propietario indicó que esta integración solo se considerará si no tiene costo; primero hay que buscar opciones gratuitas y el desarrollo propio es último recurso.

## Decisión

No comprar ni adoptar Scaffolding/ScaffoldingExtension de pago. Evaluar primero el flujo gratuito de Geyser Rainbow más creación/ajuste manual de resource pack y mappings. Rainbow es una herramienta experimental de cliente que requiere Fabric; solo se considerará un candidato de autoría de recursos, no un conversor completo garantizado.

Si el flujo gratuito no cubre el contenido requerido, documentar las limitaciones y el costo de operación manual antes de proponer cualquier desarrollo. El código propio se considera únicamente como último recurso, mediante una decisión separada. Esta decisión no aprueba ni descarta la compra de Nexo, cuyo precio se registra aparte en la matriz técnica.

## Consecuencias

### Positivas

- Evita el costo de licencia de Scaffolding y reduce dependencia de un servicio externo de conversión.
- Mantiene alternativas gratuitas y manuales como primera opción.
- Alinea el trabajo propio con la preferencia del propietario de integrar lo existente.

### Negativas y mitigaciones

- El proceso Rainbow/manual puede requerir más trabajo editorial y mantenimiento por cambio de recurso. Medir la carga en fase 4 antes de automatizar.
- Rainbow está marcado experimental; limitarlo a autoría y revisar mappings/packs generados en el staging, sin desplegarlos por esta decisión.
- Un flujo manual puede no representar todos los recursos, GUIs o muebles Nexo. Registrar cobertura por tipo de recurso y proponer ajustes al alcance o a la herramienta.

## Referencias

- [Producto y precio de Scaffolding](https://nexomc.com/products/scaffolding), consultado el 2026-12-13.
- [Geyser Rainbow](https://github.com/GeyserMC/Rainbow), estado, requisitos y capacidades consultados el 2026-12-13.
- [Packs de recursos con Geyser](https://geysermc.org/wiki/geyser/packs/), consultado el 2026-12-13.
- [Matriz documental de compatibilidad](../architecture/PLUGIN_COMPATIBILITY_2026-12-13.md).
