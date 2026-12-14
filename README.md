# Goldcraft

### Una aventura de Minecraft para jugar juntos, desde Chile y para Latinoamérica

Goldcraft es el proyecto de una comunidad de Minecraft con un mundo **Survival RPG**: sobrevives, exploras, mejoras a tu personaje y compartes aventuras con otras personas. La idea es que puedan jugar juntas personas que usan Minecraft **Java** en computador y **Bedrock** en computador o móvil.

> **Estado actual:** estamos diseñando y comprobando el proyecto. Todavía no hay un servidor Goldcraft abierto para jugar.

**Ir a:** [La aventura](#la-aventura) · [Tu experiencia](#tu-experiencia) · [Apoyo y comunidad](#apoyo-y-comunidad) · [Acceso y registro](#acceso-y-registro) · [Plugins](#plugins) · [Estado](#estado-del-proyecto) · [Documentos](#documentos)

## La aventura

```mermaid
flowchart LR
    Java[Jugador de Java] --> Mundo[Un mundo compartido]
    Bedrock[Jugador de Bedrock] --> Mundo
    Mundo --> Inicio[Lobby y primera zona]
    Inicio --> Progreso[Explorar y mejorar habilidades]
    Progreso --> MundoVivo[NPC, misiones y economía]
    MundoVivo --> Equipo[Mazmorra y actividades con amigos]
    Equipo --> Progreso
```

*Así imaginamos la experiencia. El recorrido todavía debe probarse con jugadores Java y Bedrock.*

## Tu experiencia

| Entras al mundo | Te aventuras | Sigues progresando |
|---|---|---|
| Llegas a un lobby sencillo que te orienta. | Exploras una primera zona y sobrevives en un mundo persistente. | Desarrollas habilidades y consigues equipo jugando. |
| Puedes jugar desde Java o Bedrock. | Hablas con personajes y completas misiones. | Comercias con una economía común y puedes volver a una mazmorra con otras personas. |
| Aprendes qué hacer sin necesitar una guía externa. | Construyes una base y proteges tu terreno. | Participas en eventos y en una actividad social, como un parkour. |

El primer lanzamiento se centrará en **una aventura completa y cuidada**: lobby, Survival RPG, primera zona, habilidades, economía, personajes y misiones, primera mazmorra, actividad social y eventos programados.

### ¿Qué dejamos para después?

Los minijuegos completos, como BedWars o SkyWars, varios mundos, los gremios avanzados y una network grande quedan para etapas posteriores. Primero queremos comprobar que la aventura principal es entretenida, estable y funciona bien para ambas ediciones.

## Apoyo y comunidad

La idea es que Goldcraft se financie con compras opcionales y colaboraciones, sin cobrar por ganar:

| Forma | Qué significa |
|---|---|
| **Rango de apoyo o membresía** | Un título o etiqueta visible y beneficios de personalización. No da poderes de staff ni ventajas competitivas. |
| **Cosméticos** | Partículas, efectos, mascotas visuales, títulos, animaciones y decoración. |
| **Pase de temporada o de batalla** | Desafíos y recompensas por jugar y participar en eventos. Se propone una ruta gratuita y una premium opcional con recompensas cosméticas; precios y duración siguen pendientes. |
| **Colaboraciones con YouTubers y streamers** | Los creadores invitados podrían recibir el rol visual **Creador Goldcraft**, cosméticos y participación en eventos acordados. El rol no da permisos administrativos. |

Un **rango de comunidad** es distinto de un rol de trabajo como moderación o administración. Los permisos del equipo se asignarán aparte y según su responsabilidad. No se ha elegido todavía la tienda ni el plugin para vender productos o entregar pases. Los creadores deberán indicar claramente si la colaboración incluye pago, patrocinio o regalos. Consulta la [propuesta de rangos, monetización y creadores](docs/product/MONETIZATION_AND_CREATOR_PROGRAM.md).

## Cómo tomaremos decisiones

- **Una sola experiencia compartida:** Java y Bedrock deberían encontrarse en el mismo mundo y compartir el progreso previsto.
- **Inicio simple:** una persona con Bedrock comprado no necesita comprar Java para entrar: Geyser + Floodgate es la ruta prevista. El vínculo de progreso entre ediciones, si hace falta, debería ser opcional y fácil de usar.
- **Progresión entretenida:** RPGSkills es el candidato que queremos probar primero para habilidades, equipo y criaturas; sus misiones aún deben evaluarse para ver si permiten crear las historias de Goldcraft.
- **Pocos complementos, bien elegidos:** usaremos herramientas existentes antes de crear sistemas propios. El desarrollo a medida será el último recurso y solo para conectar piezas cuando sea necesario.
- **Sin ventajas por pagar:** rangos, pase y cosméticos no deberían vender poder, progreso acelerado ni ventaja sobre otros jugadores. Detalles comerciales y legales aún requieren revisión.

## Acceso y registro

**Sí, AuthMeReloaded puede configurar los comandos usuales `/register` y `/login`.** También ofrece recordar la sesión, así que no siempre hay que escribir la contraseña al volver.

Pero hay dos casos distintos:

- **Tiene Bedrock comprado, pero no Java:** Geyser + Floodgate permite entrar sin tener una licencia Java. No hace falta poner una contraseña de Goldcraft para autenticar una cuenta Java.
- **No tiene ninguna copia oficial de Minecraft:** AuthMe puede proteger un servidor que haya desactivado la verificación oficial de cuentas Java. Eso abre riesgos de suplantación y la guía oficial de Minecraft dice que solo se debe dar acceso a usuarios con una copia genuina pagada. Por eso esta opción no está aprobada para Goldcraft.

Además, la versión de AuthMe 6.0.1 del servidor de referencia aparece publicada hasta Minecraft 26.2, no 26.3. No podemos dar por confirmada su compatibilidad con nuestra versión. Lee el análisis de [acceso y autenticación](docs/security/PLAYER_AUTHENTICATION_OPTIONS.md) antes de elegir una ruta.

## Plugins

Estamos comparando herramientas ya existentes para cubrir distintas tareas. **No se ha instalado ni validado ninguna combinación en Goldcraft.** Que una página diga que un plugin es compatible no demuestra por sí solo que funcione junto con los demás.

| Necesidad | Candidato sencillo | Qué falta comprobar |
|---|---|---|
| Servidor y mundo | Paper 26.3 con Java 25 | Arranque y funcionamiento del conjunto real. |
| Entrada desde Bedrock | Geyser y Floodgate | Conexión, cuentas y experiencia en móvil. |
| Grupos y permisos | LuckPerms | Mantener rangos de comunidad separados de permisos de staff. No procesa compras. |
| Comandos y economía básica | EssentialsX | Que sea el único dueño del saldo y no duplique recompensas. |
| Habilidades, equipo y criaturas | RPGSkills | Que cubra lo que queremos, sus misiones, el pack de recursos y el juego en Bedrock. |
| Terrenos protegidos | GriefPrevention3D | Seguridad, permisos y persistencia. |
| Misiones narrativas propias | Citizens y BetonQuest, si hicieran falta | Encontrar una opción adecuada para Paper 26.3; hay diferencias entre versiones estables y de desarrollo. |
| Registro con contraseña | AuthMeReloaded, solo si se aprueba la ruta | Su necesidad, conflicto con la política de Minecraft y compatibilidad con 26.3. No está instalado ni elegido. |

La comparación completa, los plugins que se solapan y las razones para dejar otros para después están en la [propuesta de stack esencial](docs/architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md). La [revisión de la lista de plugins del servidor de referencia](docs/architecture/FRIEND_SERVER_PLUGIN_REVIEW_2026-12-14.md) también explica cuáles podrían servir y cuáles repiten funciones.

## Estado del proyecto

| Estado | Qué significa |
|---|---|
| ✅ Fundación y alcance definidos | La visión, las reglas principales y lo que queremos incluir en el primer lanzamiento están documentados. |
| ✅ Seguridad y operación diseñadas en documentos | Se identificaron riesgos y medidas necesarias; todavía no están implementadas. |
| 🟡 Pruebas técnicas pendientes | Aún hay que preparar un entorno aislado y probar plugins, conexiones Java/Bedrock, progreso y copias de seguridad. |
| ⏳ Desarrollo y beta futuros | El servidor de juego y sus sistemas todavía no están construidos. |

La siguiente etapa es una prueba controlada, después de resolver decisiones sobre cuentas, economía, privacidad, presupuesto y copias de seguridad. **No se ha creado infraestructura ni se ha desplegado un servidor.** Las versiones, licencias, costos y compatibilidad real también deben comprobarse antes de decidir qué usar.

### Metas para la futura beta

Estos son objetivos iniciales aprobados para evaluar el producto cuando exista una beta; **todavía no son resultados medidos ni promesas de capacidad**:

| Qué observar | Objetivo inicial |
|---|---:|
| Nuevos jugadores que llegan a su primer objetivo | 70% o más |
| Jugadores que regresan al día siguiente / a la semana / al mes | 25% / 12% / 5% o más |
| Pruebas de los recorridos importantes en Java y Bedrock | Todos deben completarse sin bloqueos críticos |
| Prueba técnica inicial | 25 jugadores simultáneos durante 60 minutos; sirve para evaluar, no para prometer capacidad del servidor |

Los resultados se revisarán por separado para Java y Bedrock cuando la cantidad de participantes permita una comparación útil. Consulta la [definición completa de métricas](docs/product/MVP_SUCCESS_METRICS.md).

## Documentos

**Si solo quieres conocer el proyecto**, con esta página tienes el resumen. Si quieres más detalle, puedes seguir este orden:

1. [La idea, el público y el plan de lanzamiento](docs/PRODUCT_BRIEF.md)
2. [Qué vivirá el jugador y cómo se organiza el mundo](docs/product/DOMAIN_AND_MVP.md)
3. [La lista de funciones del primer lanzamiento](docs/backlog/MVP.md)
4. [Las etapas y lo que falta para avanzar](docs/backlog/ROADMAP.md)
5. [Rangos, cosméticos, pases y colaboraciones](docs/product/MONETIZATION_AND_CREATOR_PROGRAM.md)
6. [Opciones de acceso y registro](docs/security/PLAYER_AUTHENTICATION_OPTIONS.md)
7. [Los plugins considerados y sus límites](docs/architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md)
8. [Índice de toda la documentación](docs/README.md)

El [registro de decisiones](docs/adr/DECISIONS.md), los [riesgos](docs/security/RISKS_AND_ASSUMPTIONS.md), la [privacidad](docs/security/DATA_AND_PRIVACY.md) y los [planes de operación y pruebas](docs/ops/OCI_STAGING_PLAN.md) contienen detalles para cuando quieras profundizar.
