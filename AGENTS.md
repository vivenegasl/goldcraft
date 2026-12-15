# Instrucciones para agentes — Minecraft Network LATAM

## Alcance y fuentes de verdad
- Trabaja dentro de este repositorio. El Metamarco completo está versionado en `docs/governance/METAMARCO_CANONICO.md`; léelo antes de tareas sustantivas y mantenlo sin cambios salvo solicitud expresa del propietario.
- Jerarquía: Metamarco para ingeniería y gobernanza; `docs/PRODUCT_BRIEF.md` para producto; documentación oficial vigente para verificar tecnología; ADRs para decisiones arquitectónicas específicas; código/configuración para el comportamiento implementado.
- El brief canónico está en `docs/PRODUCT_BRIEF.md`. No lo muevas ni sobrescribas sin una solicitud expresa.
- Separa hechos, requisitos del brief, hipótesis, propuestas y validaciones. Si las fuentes discrepan, documenta el conflicto y propone resolución; no elijas silenciosamente.
- Para empezar, sigue `docs/governance/WORKFLOW_FOR_CODEX.md`; considera README una explicación amigable, no fuente técnica superior.

## Límites y decisiones a preservar
- Fase 4 permite preparar y validar localmente el Compose del staging; no crees recursos OCI hasta documentar región de inicio, elegibilidad Always Free, cuotas libres y estimación total USD 0. Si no se puede verificar, detente y registra el bloqueo.
- OCI es el destino inicial; Chile Central es candidata. Ampere A1 2 OCPU/12 GB no garantiza capacidad ni rendimiento.
- El stack y sus artefactos están fijados para evaluación, no implican compatibilidad integrada. Revisa manifiesto, hashes y licencias; nunca subas JARs, mundos, claves o secretos a Git.
- Un único proceso Paper inicialmente. Velocity y separación de servidores requieren necesidad demostrable. Survival RPG es el producto central; no adelantes minijuegos completos.
- RPGCore coordina dominio e integraciones; no dupliques responsabilidades de plugins existentes sin justificarlo.
- No introduzcas dependencias sin necesidad, alternativa considerada y justificación documentada.
- AuthMe con `/register` y `/login` y `online-mode=false` se limita al staging privado de testers. Documenta el riesgo de suplantación y el conflicto con las Usage Guidelines; no lo describas como cumplimiento aprobado para beta o lanzamiento.
- La línea base vigente es Paper 26.1.2/Java 25 (ADR-006). RPGSkills 1.0.20 y Citizens+BetonQuest 3.2.0 se prueban en perfiles y volúmenes separados; el Citizens fijado es un snapshot. ViaVersion 5.13.0 es necesario para Geyser sobre este backend. Soporte declarado no equivale a compatibilidad integrada. La prueba local de Paper 26.1.2 encontró errores en RPGSkills 1.0.20; no marcarlo compatible. Trivy reporta críticos en el digest itzg actual; no desplegarlo hasta resolver el bloqueo documentado.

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
- DoD: cambio dentro del alcance; criterios aceptados satisfechos; validaciones pertinentes y resultados registrados; análisis de seguridad/dependencias apropiado; documentación y ADR actualizados; sin secretos; revisión de cambios completa. Si una condición no aplica o no se pudo ejecutar, decláralo, no la simules.
- El propietario autorizó commits y push a `main` para este proyecto. Publica cambios terminados con mensajes claros y confirma que el árbol quede limpio; el permiso de publicar no autoriza gastar ni crear infraestructura fuera de las puertas anteriores.
