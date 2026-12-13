# Instrucciones para agentes — Minecraft Network LATAM

## Alcance y fuentes de verdad
- Trabaja exclusivamente dentro de este repositorio (`minecraft/`). El Metamarco está en `../docs/METAMARCO_TRABAJO_PROJECT_LEADER.md`: puedes leerlo, pero no modificarlo. No inspecciones ni uses otros proyectos.
- Jerarquía: Metamarco para ingeniería y gobernanza; `docs/PRODUCT_BRIEF.md` (actualmente `../minecraft/docs/PRODUCT_BRIEF.md`) para producto; documentación oficial para verificar tecnología; ADRs para decisiones arquitectónicas específicas; código/configuración para el comportamiento implementado.
- El brief canónico está en `docs/PRODUCT_BRIEF.md`. No lo muevas ni sobrescribas sin una solicitud expresa.
- Separa hechos, requisitos del brief, hipótesis, propuestas y validaciones. Si las fuentes discrepan, documenta el conflicto y propone resolución; no elijas silenciosamente.

## Límites y decisiones a preservar
- No despliegues infraestructura, instales plugins ni implementes el servidor durante la fase de fundación.
- OCI es el destino inicial; Chile Central es candidata. Ampere A1 2 OCPU/12 GB es una configuración a evaluar, no capacidad garantizada. Verifica recursos Always Free.
- Paper, Geyser/Floodgate, Nexo y los componentes descritos en el brief son elecciones de partida, no compatibilidades probadas. No fijes versiones Minecraft/Paper/Java sin investigación y registro de fecha/fuentes.
- Un único proceso Paper inicialmente. Velocity y separación de servidores requieren necesidad demostrable. Survival RPG es el producto central; no adelantes minijuegos completos.
- RPGCore coordina dominio e integraciones; no dupliques responsabilidades de plugins existentes sin justificarlo.
- No introduzcas dependencias sin necesidad, alternativa considerada y justificación documentada.

## Documentación y decisiones
- Mantén documentación concisa, trazable y en español salvo nombres técnicos.
- Etiqueta decisiones como Aceptada, Propuesta, Pendiente de validación, Rechazada u Obsoleta. Una intención en el brief no prueba viabilidad técnica.
- Crea ADR numerado en `docs/adr/` con formato Nygard: título, estado, contexto, decisión, consecuencias positivas y negativas/mitigaciones. Incluye fuentes y fecha cuando la decisión dependa de evidencia técnica. No conviertas automáticamente cada componente del brief en ADR aceptado.
- Cada historia futura requiere criterios de aceptación, prioridad MoSCoW, DoR/DoD y al menos dos escenarios Gherkin (camino feliz y excepción/borde).
- SAD y C4 deben distinguir estado actual, propuesta y validación pendiente.

## Seguridad
- Security by Design, mínimo privilegio, secretos fuera de Git. No pegues credenciales, tokens ni datos personales.
- Considera cuentas de juego, autenticación Java/Bedrock, permisos administrativos, exploits/duplicación y auditoría de transacciones económicas.
- Define backups y recuperación verificable antes de producción; no afirmes restauración probada sin evidencia.
- No modifiques infraestructura productiva sin autorización explícita. Nunca ejecutes despliegues en esta fase.

## Pruebas y Definition of Done
- Para cambios de software, selecciona pruebas unitarias/integración apropiadas y compatibilidad real Java/Bedrock cuando aplique. Rendimiento/concurrencia se mide cuando los requisitos lo justifiquen.
- No declares compatibilidad porque algo compile ni por una afirmación sin fuente. Registra lo probado, entorno y resultado.
- DoD: cambio dentro del alcance; criterios aceptados satisfechos; pruebas pertinentes ejecutadas y resultados registrados; análisis de seguridad/dependencias apropiado; documentación y ADR actualizados; sin secretos; revisión de cambios completa. Si una condición no aplica o no se pudo ejecutar, decláralo, no la simules.
- No hagas commits, pushes ni despliegues sin autorización explícita.

