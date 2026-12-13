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

## Dirección aceptada por el propietario
| Tema | Decisión | Estado |
|---|---|---|
| Descubrimiento MVP | Conservar el alcance de lanzamiento del brief y priorizarlo con MoSCoW | Aceptada como método; prioridades concretas pendientes |
| Métricas MVP | Definir métricas y presentar umbrales candidatos para aprobación | Aceptada como método; umbrales pendientes |

## Propuesta inicial
| Tema | Propuesta | Estado |
|---|---|---|
| Fundación documental | Mantener brief, índice, SAD inicial, roadmap y riesgos/supuestos en el repositorio | Completada; auditoría en `docs/FOUNDATION_AUDIT.md` |
| Arquitectura | C4 mínimo como hipótesis de partida descrita en SAD | Pendiente de validación |

## Propuestas de fase 1 pendientes de aprobación
- Clasificación MoSCoW de historias de lanzamiento en `docs/backlog/MVP.md`.
- Umbrales y condiciones de medición en `docs/product/MVP_SUCCESS_METRICS.md`.
- Parkour como primera actividad social y evento programado como Should; confirmar equivalencia/alcance.
- Identidad canónica y vinculación Java/Bedrock; propiedad de moneda/recompensas; party y reglas de abandono/reintento de mazmorra.

## Pendiente de validación técnica
- Versiones exactas de Minecraft, Paper, Java y plugins; compatibilidad mutua y con Bedrock.
- Disponibilidad, costos y capacidad de OCI en Chile Central; sizing mediante pruebas.
- Pipeline Nexo/Scaffolding/ScaffoldingExtension/Geyser Rainbow y mappings.
- Modelo de identidad, persistencia propia, transacciones/auditoría económica y recuperación.
- Diseño de mazmorras públicas y criterio para instancias privadas.

## ADRs individuales
Aún no se han registrado ADRs numerados. Crear ADR cuando exista una decisión arquitectónica concreta con alternativas y consecuencias verificadas; seguir estructura Nygard (título, estado, contexto, decisión, consecuencias positivas y negativas/mitigaciones). No formalizar componentes del brief como decisiones técnicas probadas.
