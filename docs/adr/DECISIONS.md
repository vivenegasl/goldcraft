# Registro de decisiones conocidas y pendientes

Este índice evita atribuir evidencia técnica a decisiones de producto. Las decisiones de partida reflejan el brief v0.2; no equivalen a compatibilidad probada.

## Aceptada en el brief (intención de producto/planificación)
| Tema | Decisión de partida | Fuente |
|---|---|---|
| Mercado | Chile primero; expansión a México condicionada a validación | Brief §§1–2 |
| Experiencia | Survival RPG central; mazmorras pilar; minijuegos completos después de validar | Brief §§3–4, 7 |
| Crossplay | Mundo y progresión compartidos Java/Bedrock | Brief §§1, 8 |
| Monetización | Cosmética y membresías sin pay-to-win | Brief §11 |
| Infraestructura | OCI; Chile Central candidata; A1 2 OCPU/12 GB por evaluar, Always Free no garantizado | Brief §14 |
| Topología | Un proceso Paper inicial; Velocity y separación solo ante necesidad demostrable | Brief §§9, 14 |

## Propuesta inicial
| Tema | Propuesta | Estado |
|---|---|---|
| Documentación | Mantener brief actual en `docs/PRODUCT_BRIEF.md`; crear índice, SAD, backlog de ingeniería y matriz de riesgos | Preparada para revisión |
| Arquitectura | C4 mínimo como hipótesis de partida descrita en SAD | Pendiente de validación |

## Pendiente de validación técnica
- Versiones exactas de Minecraft, Paper, Java y plugins; compatibilidad mutua y con Bedrock.
- Disponibilidad, costos y capacidad de OCI en Chile Central; sizing mediante pruebas.
- Pipeline Nexo/Scaffolding/ScaffoldingExtension/Geyser Rainbow y mappings.
- Modelo de identidad, persistencia propia, transacciones/auditoría económica y recuperación.
- Diseño de mazmorras públicas y criterio para instancias privadas.

## ADRs individuales
Aún no se han registrado ADRs numerados. Crear ADR cuando exista una decisión arquitectónica concreta con alternativas y consecuencias verificadas; seguir estructura Nygard (título, estado, contexto, decisión, consecuencias positivas y negativas/mitigaciones). No formalizar componentes del brief como decisiones técnicas probadas.
