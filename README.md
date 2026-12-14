# Minecraft Network LATAM

Fundación de ingeniería para una network comercial de Minecraft dirigida inicialmente a Chile, con Java y Bedrock y Survival RPG como experiencia principal. El alcance inicial contempla progresión, economía, misiones, primera mazmorra y actividades sociales básicas; la expansión de modalidades depende de validar retención y operación.

## Estado

Planificación documental. Fases 0–2 cerradas en su alcance aprobado; fase 3 completada en diseño documental, con decisiones propuestas aún pendientes. La línea base documental es Minecraft Java/Paper 26.3 y Java 25; el stack mínimo y sus riesgos están en [stack esencial](docs/architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md). No hay servidor, infraestructura, controles implantados ni compatibilidades integradas verificadas en este repositorio.

## Estado de fase

Fases 0–2 están cerradas en sus alcances aprobados; fase 3 dejó preparado el diseño documental de seguridad y operación. Ver [roadmap](docs/backlog/ROADMAP.md), [modelo de amenazas](docs/security/THREAT_MODEL.md), [datos y privacidad](docs/security/DATA_AND_PRIVACY.md), [preparación operativa](docs/ops/OPERATIONS_READINESS.md) y [plan de staging OCI](docs/ops/OCI_STAGING_PLAN.md). La siguiente es fase 4 en staging aislado, bloqueada hasta resolver aprobaciones de identidad/economía/privacidad/edad/backups/presupuesto y validar las cuotas de la tenancy. No se ha creado infraestructura ni ejecutado pruebas de clientes.

## Empezar por aquí

1. [Instrucciones para agentes](AGENTS.md)
2. [Índice documental](docs/README.md)
3. [Brief maestro](docs/PRODUCT_BRIEF.md)
4. [Borrador SAD](docs/architecture/SAD.md)
5. [Registro de decisiones](docs/adr/DECISIONS.md)
6. [Roadmap de ingeniería](docs/backlog/ROADMAP.md)
7. [Riesgos y supuestos](docs/security/RISKS_AND_ASSUMPTIONS.md)
8. [Modelo de amenazas](docs/security/THREAT_MODEL.md)
9. [Preparación operativa](docs/ops/OPERATIONS_READINESS.md)

El Metamarco normativo se encuentra fuera de este repositorio, en `../docs/METAMARCO_TRABAJO_PROJECT_LEADER.md`; es de solo lectura para este proyecto.

## Estado de validación

Stack, versiones, licencias, compatibilidad Java/Bedrock, capacidad OCI, costos y controles operativos requieren verificación antes de implementar o desplegar. No se han creado artefactos de infraestructura ni código de servidor.
