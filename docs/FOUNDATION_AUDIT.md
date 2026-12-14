# Auditoría de fundación — Minecraft Network LATAM

**Fecha de corte:** 2026-12-13 (hora de Chile)  
**Alcance:** carpeta `Minecraft/` y lectura de `../docs/METAMARCO_TRABAJO_PROJECT_LEADER.md`, que permanece fuera del repositorio y es de solo lectura. La auditoría no abarca otras carpetas del portafolio.

## Estado encontrado antes de inicializar el repositorio

- La carpeta del proyecto contenía únicamente `docs/PRODUCT_BRIEF.md`.
- El brief era la única documentación del producto disponible dentro del proyecto; no se encontraron duplicados ni ADRs.
- No existía repositorio Git en `Minecraft/` ni en sus directorios padre detectables por Git.
- El remoto indicado por el propietario no tenía referencias publicadas en el momento de la consulta.
- El Metamarco sí estaba disponible en la carpeta hermana `docs/`; se leyó sin modificarlo.

## Estado al cierre de la fundación

- Repositorio aislado en `Minecraft/`, con `origin` apuntando a `https://github.com/vivenegasl/goldcraft.git`.
- Rama `main` publicada y siguiendo `origin/main`; commit de fundación `8628f84` (`docs: establish Minecraft project foundation`).
- Árbol limpio antes de iniciar los artefactos de descubrimiento descritos en esta auditoría.
- Documentos presentes: `AGENTS.md`, `README.md`, `.gitignore`, brief maestro, índice, SAD inicial, registro de decisiones, roadmap y registro de riesgos/supuestos.
- No hay código de servidor, plugins instalados, infraestructura, versiones fijadas ni compatibilidad técnica verificada.

## Decisiones y vacíos documentales observados

- Las decisiones de mercado, experiencia, crossplay, monetización, OCI y topología aparecen en el brief como premisas del proyecto; no se encontraron ADRs que validen técnicamente el stack.
- El SAD es un borrador: los contextos, contratos, identidad, persistencia y operaciones requieren definición.
- No hay historias de usuario detalladas, criterios Gherkin, glosario ubicuo ni modelo de amenazas formal.
- Los riesgos de compatibilidad Java/Bedrock, abuso de permisos, duplicación/fraude económico, capacidad OCI y recuperación están identificados, pero carecen de evidencia de mitigación probada.
- Las versiones de Minecraft, Paper, Java y plugins, los costos/capacidad OCI, la restauración de backups y cualquier umbral de operación siguen pendientes.

## Riesgos iniciales

| Riesgo | Evidencia disponible | Acción prevista |
|---|---|---|
| Dependencias candidatas incompatibles con crossplay o entre sí | El brief enumera componentes, sin matriz de versiones probada | Verificación oficial y pruebas controladas en fases posteriores |
| Alcance inicial amplio sin criterios observables | Brief estratégico sin backlog de historias | Descubrimiento, MoSCoW y criterios Gherkin en fase 1 |
| Capacidad y disponibilidad OCI inciertas | El brief declara A1 como configuración a evaluar | Revisar cuotas/costos y medir antes de dimensionar |
| Explotación o pérdida de progresión/economía | Sin modelo de amenazas ni restauración probada | Definir controles, auditoría y recuperación antes de beta/producción |
| Confundir componentes propuestos con compatibilidad aceptada | No existen ADRs ni pruebas del stack | Mantener estados y fuentes explícitos; abrir ADRs solo con evidencia y alternativas |

## Criterio de cierre de fase 0

La fundación documental está publicada, el repositorio es independiente y limpio, las fuentes y límites del proyecto están enlazados, y los vacíos se han registrado sin inventar decisiones técnicas. **Fase 0: completada.** La fase 1 comienza como trabajo de descubrimiento documental; sus prioridades y métricas permanecen propuestas hasta aprobación del propietario.

### Actualización posterior — 2026-12-13

El propietario aprobó el modelo de dominio, las prioridades MoSCoW y el baseline de métricas. **Fase 1 está completada**; el estado vigente y el plan de fases siguientes se mantienen en [ROADMAP.md](backlog/ROADMAP.md). Esta actualización no cambia el inventario ni el estado técnico observado al cierre de fase 0.
