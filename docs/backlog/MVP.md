# Backlog de lanzamiento MVP

**Estado:** aprobado para planificación por el propietario el 2026-12-13. Las prioridades MoSCoW ordenan el alcance inicial; cada historia aún requiere resolver sus dependencias y cumplir DoR antes de implementación.
**Trazabilidad:** [brief maestro](../PRODUCT_BRIEF.md), [dominio y alcance](../product/DOMAIN_AND_MVP.md), [roadmap](ROADMAP.md).

## Convenciones

- **Must:** necesario para la propuesta de lanzamiento descrita en el brief.
- **Should:** importante para la experiencia del lanzamiento, puede secuenciarse después del núcleo si el tiempo/estabilidad lo exige.
- **Could:** valor adicional sin bloquear la primera versión.
- **Won’t (este lanzamiento):** explícitamente diferido; no significa que nunca se hará.
- Dependencias e integraciones reflejan candidatos del brief, no compatibilidades probadas.
- Los criterios Gherkin son objetivos de aceptación aprobados para el backlog. Identidad Java/Bedrock, recompensas y operación requieren definición antes de implementar las historias afectadas.

## Épica E1 — Acceso y experiencia inicial

### US-001 — Entrar al mundo compartido desde Java y Bedrock
**Prioridad:** Must. **Actor:** jugador Java o Bedrock.
**Resultado:** conectar a la misma experiencia y compartir el mundo autoritativo.
**Criterios:** el recorrido de conexión está disponible en clientes acordados; la sesión se identifica de forma segura; un fallo de conexión no altera el progreso.
**Dependencias:** decisión de identidad/cuenta; versiones y compatibilidad de Paper/Geyser/Floodgate por verificar.
**Riesgos:** asociación incorrecta de identidades, diferencias de protocolo/UX; no enlazar cuentas solo por nombre visible.

```gherkin
Feature: Acceso crossplay
  Scenario: Jugadores de ambas ediciones entran al mundo compartido
    Given un jugador Java y un jugador Bedrock con acceso válido
    When ambos se conectan a la network
    Then ambos aparecen en el mundo Survival autoritativo
    And pueden observar e interactuar con el mismo estado compartido permitido

  Scenario: Sesión Bedrock rechazada por una condición de acceso
    Given un cliente Bedrock cuya sesión no satisface la política de acceso configurada
    When intenta conectarse
    Then el servidor rechaza la sesión con un mensaje comprensible
    And no crea ni modifica progreso para una identidad no validada
```

### US-002 — Orientarse desde el lobby y comenzar Survival
**Prioridad:** Must. **Actor:** jugador nuevo.
**Resultado:** comprender cómo iniciar y llegar a la primera zona sin ayuda externa.
**Criterios:** el punto de entrada comunica las opciones disponibles; la orientación conduce a Survival y no promete modalidades inexistentes.
**Dependencias:** US-001, mapa/textos del lobby y zona inicial.
**Riesgos:** sobrecargar el inicio con información; cambios de interfaz entre controles táctiles y teclado/ratón.

```gherkin
Feature: Primera sesión
  Scenario: El jugador nuevo inicia su aventura
    Given un jugador que entra por primera vez al lobby
    When sigue la orientación inicial
    Then puede identificar Survival RPG como experiencia principal
    And llega a la primera zona con instrucciones para su siguiente acción

  Scenario: El jugador vuelve antes de terminar la orientación
    Given un jugador que sale durante la orientación inicial
    When vuelve a conectarse
    Then puede reanudar o volver a iniciar la orientación
    And no pierde ni duplica progreso por repetirla
```

## Épica E2 — Survival, mundo y progresión

### US-003 — Sobrevivir, construir y proteger terrenos
**Prioridad:** Must. **Actor:** jugador recurrente.
**Resultado:** desarrollar una base en el mundo persistente con límites de protección comprensibles.
**Criterios:** cambios permitidos persisten al reconectar; una persona no autorizada no altera una parcela protegida.
**Dependencias:** mundo persistente, definición de parcelas y permisos; GriefPrevention3D 19.3.2 candidato para claims en 26.1.2, sujeto a pruebas de permisos/persistencia y revisión del fork; ver [stack esencial](../architecture/ESSENTIAL_PLUGIN_STACK_2026-12-15.md).
**Riesgos:** pérdida de construcciones, falsos permisos y conflictos entre reglas de plugins.

```gherkin
Feature: Mundo Survival protegido
  Scenario: El propietario conserva su construcción
    Given un jugador con una parcela protegida en Survival
    When construye y vuelve a conectarse después
    Then la construcción permanece en el mundo
    And el propietario puede seguir interactuando con ella

  Scenario: Otro jugador intenta modificar una parcela protegida
    Given una parcela protegida cuyo propietario no autorizó a otro jugador
    When ese jugador intenta romper o colocar bloques dentro de ella
    Then la acción es denegada
    And el mundo protegido permanece sin cambios
```

### US-004 — Explorar la primera zona de aventura
**Prioridad:** Must. **Actor:** jugador nuevo o recurrente.
**Resultado:** recorrer una zona inicial con objetivos que enseñan la experiencia RPG.
**Criterios:** la zona puede descubrirse desde el flujo inicial; al menos una ruta/objetivo se completa sin depender de contenido futuro.
**Dependencias:** US-002, diseño de zona y narrativa.
**Riesgos:** navegación poco clara y restricciones Bedrock en combate/interacción.

```gherkin
Feature: Primera zona
  Scenario: El jugador completa el objetivo inicial de exploración
    Given un jugador que llegó a la primera zona
    When sigue las señales y alcanza el objetivo introductorio
    Then recibe confirmación de progreso
    And queda orientado hacia una actividad siguiente disponible

  Scenario: El jugador intenta activar un objetivo fuera de contexto
    Given un objetivo de la zona que requiere una condición previa
    When el jugador interactúa antes de cumplirla
    Then el objetivo no avanza indebidamente
    And se informa qué condición le falta
```

### US-005 — Desarrollar habilidades mediante el juego
**Prioridad:** Must. **Actor:** jugador Survival.
**Resultado:** mejorar habilidades mediante actividades y ver el progreso obtenido.
**Criterios:** actividad elegible actualiza progreso conforme a reglas visibles; el jugador puede consultar sus habilidades; el pago no es requisito de progreso.
**Dependencias:** decisión de reglas de progresión; RPGSkills 1.0.20 es la preferencia de producto, pero su arranque local falló y queda bloqueado hasta corrección del proveedor. Si no se resuelve, reabrir comparación con AuraSkills + MythicMobs con alcance mínimo. No ejecutar sistemas duplicados a la vez. RPGCore solo coordinará integraciones y no implementará desbloqueos propios.
**Riesgos:** recompensa duplicada, exploit de eventos repetidos y diferencias de control Java/Bedrock.

```gherkin
Feature: Progresión de habilidades
  Scenario: Actividad válida incrementa una habilidad
    Given un jugador que realiza una actividad asociada a una habilidad
    When la actividad se completa según las reglas publicadas
    Then su progreso de habilidad se incrementa una vez
    And el jugador puede consultar el avance actualizado

  Scenario: Repetición no válida de una recompensa
    Given un evento de progreso que ya fue contabilizado
    When el mismo evento se intenta procesar nuevamente
    Then no se concede progreso duplicado
    And el estado del personaje permanece consistente
```

## Épica E3 — Misiones, economía y contenido cooperativo

### US-006 — Aceptar y completar misiones mediante NPC
**Prioridad:** Must. **Actor:** jugador Survival.
**Resultado:** recibir objetivos narrativos y recompensas entendibles.
**Criterios:** el jugador puede aceptar, consultar y completar al menos una misión inicial; una misión completada no vuelve a pagar su recompensa si se repite la entrega.
**Dependencias:** diseño de misión; RPGSkills está bloqueado por errores de arranque. Citizens + BetonQuest cargaron en perfil separado; falta autorar y probar la primera misión Goldcraft, incluidos estados, desconexión y recompensa compartida con economía/progresión. Seguir la puerta de fase 4 en el [stack esencial](../architecture/ESSENTIAL_PLUGIN_STACK_2026-12-15.md).
**Riesgos:** duplicación de recompensas y softlocks de estado.

```gherkin
Feature: Misiones iniciales
  Scenario: Entrega válida completa la misión
    Given un jugador con una misión activa y sus objetivos cumplidos
    When entrega la misión al NPC correspondiente
    Then la misión queda completada
    And el jugador recibe la recompensa definida una sola vez

  Scenario: Entrega repetida de misión completada
    Given una misión ya completada y pagada para el jugador
    When intenta entregarla nuevamente
    Then no recibe otra recompensa
    And el estado completado permanece intacto
```

### US-007 — Usar la economía sin transacciones parciales
**Prioridad:** Must. **Actor:** jugador que compra o vende.
**Resultado:** intercambiar moneda y bienes con reglas visibles.
**Criterios:** compra válida actualiza pago y bienes como una sola operación lógica; fondos insuficientes o conflicto no deja débito/recompensa parcial.
**Dependencias:** definición de moneda, propiedad del balance, registro/auditoría; EssentialsX Core como proveedor único candidato y sus trade signs para comercio básico; VaultUnlocked solo como API si misiones necesita Vault. QuickShop-Hikari se difiere salvo que el recorrido de compra/venta necesite una interfaz de cofres avanzada.
**Riesgos:** duplicación, carrera de stock, inflación y límites de consistencia de componentes externos.

```gherkin
Feature: Intercambio económico
  Scenario: Compra válida concluye completamente
    Given una tienda con el objeto disponible y un jugador con saldo suficiente
    When el jugador confirma la compra
    Then se entrega el objeto acordado
    And el saldo se reduce por el precio mostrado
    And queda evidencia de la transacción según la política aprobada

  Scenario: Fondos insuficientes no generan una operación parcial
    Given un jugador cuyo saldo es menor que el precio de compra
    When intenta confirmar la compra
    Then la compra es rechazada con un mensaje claro
    And no se modifica su saldo ni se entrega el objeto
```

### US-008 — Completar la primera mazmorra cooperativa
**Prioridad:** Must. **Actor:** grupo de 1–4 jugadores.
**Resultado:** explorar Ruinas Antiguas, resolver encuentros y derrotar al jefe.
**Criterios:** el recorrido contempla las tres zonas, cuatro tipos de enemigos, dos encuentros especiales, dos acertijos y un jefe de tres fases descritos en el brief; las recompensas respetan reglas individuales acordadas.
**Dependencias:** contenido, gestión de grupo, estado de encuentro y reglas de caída/reintento y recompensa; validar primero las raids/parties de RPGSkills. MythicMobs o MythicDungeons solo como alternativas para carencias concretas; el primer diseño es una mazmorra pública/controlada, sin exigir instancias.
**Riesgos:** exploits de botín, bloqueo del encuentro por desconexión y UX táctil en combate/acertijos.

```gherkin
Feature: Ruinas Antiguas
  Scenario: Grupo elegible completa la mazmorra
    Given un grupo dentro del rango permitido que supera zonas, acertijos y encuentros
    When derrota las tres fases del jefe final
    Then la expedición se marca completada
    And cada participante elegible recibe la recompensa definida una sola vez

  Scenario: Desconexión durante el encuentro final
    Given un grupo que pierde a un participante durante una fase del jefe
    When la conexión del participante se interrumpe
    Then el encuentro conserva un estado recuperable o termina según la regla publicada
    And la desconexión no duplica ni concede una recompensa no ganada
```

## Épica E4 — Comunidad y operación segura

### US-009 — Participar en una actividad social básica
**Prioridad:** Must. **Actor:** jugador nuevo o recurrente.
**Resultado:** compartir una actividad breve en el lobby sin competir por poder económico.
**Criterios:** existe un parkour social permanente o actividad breve equivalente; su recompensa, si la hay, no rompe progresión/economía.
**Dependencias:** diseño del lobby y regla de recompensa.
**Riesgos:** diferencias de movilidad/controles y frustración de jugadores Bedrock táctiles.

```gherkin
Feature: Actividad social básica
  Scenario: Jugador completa la actividad social
    Given un jugador que inicia la actividad disponible desde el lobby
    When completa sus objetivos
    Then recibe una confirmación y una recompensa no competitiva si está definida
    And puede regresar al flujo de Survival

  Scenario: Jugador abandona la actividad antes de terminar
    Given un jugador que inició la actividad social
    When sale del recorrido o se desconecta
    Then no recibe una recompensa de finalización
    And puede regresar al lobby sin perder su progreso de Survival
```

### US-010 — Moderar con privilegios mínimos y trazabilidad
**Prioridad:** Must. **Actor:** moderador autorizado.
**Resultado:** responder a abuso sin conceder privilegios generales ni acciones anónimas.
**Criterios:** solo roles autorizados aplican acciones definidas; cada acción administrativa queda asociada a actor, objetivo, fecha y motivo según política.
**Dependencias:** política de moderación, roles LuckPerms candidato y almacenamiento de auditoría por definir.
**Riesgos:** escalamiento de privilegios, abuso interno y almacenamiento de datos excesivo.

```gherkin
Feature: Moderación auditable
  Scenario: Moderador autorizado aplica una acción
    Given un moderador con permiso explícito y un motivo válido
    When aplica una acción de moderación disponible
    Then el objetivo recibe la acción prevista
    And queda registro de quién actuó, sobre quién, cuándo y por qué

  Scenario: Usuario sin permiso intenta moderar
    Given un usuario sin el permiso de moderación requerido
    When intenta ejecutar la acción administrativa
    Then la acción se rechaza
    And el estado del jugador objetivo no cambia
```

### US-011 — Operar un evento programado
**Prioridad:** Should. **Actor:** operador/comunidad.
**Resultado:** convocar y cerrar un evento de comunidad con horario y reglas comunicadas.
**Criterios:** el evento publicado tiene inicio, fin y participación definidos; un cierre no altera progreso/economía fuera de las reglas anunciadas.
**Dependencias:** calendario operativo y mecanismo de evento por decidir; el brief lo contempla como actividad de lanzamiento.
**Riesgos:** zona horaria/confusión de horarios, moderación y recompensas desbalanceadas.

```gherkin
Feature: Evento comunitario
  Scenario: Evento comienza según el horario anunciado
    Given un evento publicado con horario y reglas
    When llega su hora de inicio
    Then los jugadores reciben información para participar
    And el evento aplica las reglas previamente comunicadas

  Scenario: Evento se cancela por una incidencia operativa
    Given un evento anunciado que no puede ejecutarse con seguridad
    When el operador autorizado lo cancela
    Then los jugadores reciben aviso de cancelación
    And no se otorgan recompensas de participación no completada
```

## Could y Won’t para este lanzamiento

- **Could:** personalización cosmética y membresías sin ventaja competitiva, después de revisión de reglas comerciales, privacidad y operación.
- **Won’t:** minijuegos completos, matchmaking/temporadas competitivas, segunda región, Velocity, servidores independientes, instancias privadas de mazmorra y gremios avanzados. Reabrir solo con evidencia de retención, concurrencia, estabilidad y capacidad operativa.

## DoR / DoD

Aplican la DoR y DoD comunes de [ROADMAP.md](ROADMAP.md). Ninguna historia pasa a implementación hasta resolver sus dependencias que afectan identidad, recompensas, permisos o seguridad. Las prioridades y criterios quedan aceptados como baseline de planificación y pueden revisarse mediante decisión registrada.

### US-012 — Recuperar mundo y progreso desde una copia validada
**Prioridad:** Must (gate previo a beta/producción). **Actor:** operador.
**Resultado:** recuperar estado de juego y datos propios de forma consistente después de una pérdida o corrupción.
**Criterios:** existe procedimiento versionado; una restauración de prueba en entorno no productivo verifica mundo y progreso; una fuente dañada no se declara recuperada ni sobrescribe una fuente válida.
**Dependencias:** identificar datos/archivos a respaldar, retención, RPO/RTO, ubicación protegida y orden de recuperación; OCI aún no evaluado.
**Riesgos:** respaldo incompleto, corrupción silenciosa, fuga de datos o versiones incompatibles durante restauración.

```gherkin
Feature: Recuperación de datos de juego
  Scenario: Restauración de prueba recupera estado consistente
    Given una copia de seguridad registrada y un entorno no productivo aislado
    When el operador sigue el procedimiento de restauración versionado
    Then el mundo y los datos persistentes incluidos en el alcance pueden abrirse
    And una comprobación documentada confirma su consistencia

  Scenario: Copia ilegible no se considera una recuperación exitosa
    Given que la copia seleccionada no supera la comprobación de integridad
    When el operador inicia la restauración de prueba
    Then el procedimiento detiene la restauración y registra el fallo
    And conserva intactas las fuentes válidas y el estado productivo
```
