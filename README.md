# Goldcraft

### Una aventura de Minecraft para jugar juntos, desde Chile y para Latinoamérica

Goldcraft es el proyecto de una comunidad de Minecraft con un mundo **Survival RPG**: sobrevives, exploras, mejoras a tu personaje y compartes aventuras con otras personas. La idea es que puedan jugar juntas personas que usan Minecraft **Java** en computador y **Bedrock** en computador o móvil.

> **Estado actual:** Paper 26.1.2 ya arrancó en pruebas locales con Docker. RPGSkills presentó errores y no se considera compatible; Citizens + BetonQuest sí cargaron en una prueba limpia, pero sus misiones aún no se probaron. OCI no tiene una VM de Goldcraft y el escaneo de seguridad de la imagen bloquea invitar testers.

**Ir a:** [La aventura](#la-aventura) · [Tu experiencia](#tu-experiencia) · [Apoyo y comunidad](#apoyo-y-comunidad) · [Acceso y registro](#acceso-y-registro) · [Plugins](#plugins) · [Estado](#estado-del-proyecto) · [Trabajar con Codex](#trabajar-con-codex) · [Documentos](#documentos)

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
- **Progresión entretenida:** nos interesa RPGSkills, pero la versión 1.0.20 falló en el arranque local y está bloqueada. Primero probaremos la alternativa Citizens + BetonQuest para ver si permite crear las misiones de Goldcraft.
- **Pocos complementos, bien elegidos:** usaremos herramientas existentes antes de crear sistemas propios. El desarrollo a medida será el último recurso y solo para conectar piezas cuando sea necesario.
- **Sin ventajas por pagar:** rangos, pase y cosméticos no deberían vender poder, progreso acelerado ni ventaja sobre otros jugadores. Detalles comerciales y legales aún requieren revisión.

## Acceso y registro

**Sí: el staging está preparado para probar AuthMe con los comandos usuales `/register` y `/login` y sesiones.** Paper y AuthMe cargaron localmente; todavía no probamos el recorrido de una persona con cliente Java o Bedrock, la duración de sesión ni la seguridad de cuentas. No confundiremos la contraseña del servidor con una cuenta oficial de Minecraft.

Pero hay dos casos distintos:

- **Tiene Bedrock comprado, pero no Java:** Geyser + Floodgate es la ruta de acceso Bedrock prevista.
- **No tiene ninguna copia oficial:** por decisión del propietario, se probará en un staging privado con `online-mode=false` y AuthMe. Facilita `/register` y `/login`, pero alguien puede reclamar un nombre de otra persona y la contraseña no demuestra que compró Minecraft.

La guía oficial de Minecraft limita el acceso a servidores a personas con una copia genuina pagada. El staging es una prueba privada solicitada por el propietario; esto no resuelve el conflicto con esas reglas ni aprueba esa política para beta pública. El archivo exacto de AuthMe se descarga y verifica desde el [manifiesto](deploy/oci/staging/plugins.manifest.json). Aún no se probó junto a Floodgate.

## Plugins

Estamos comparando herramientas ya existentes para cubrir distintas tareas. **Solo comprobamos arranque local; no hay validación de juego ni de compatibilidad completa.** Que una página diga que un plugin es compatible no demuestra por sí solo que funcione junto con los demás.

| Necesidad | Candidato para la prueba | Qué falta comprobar |
|---|---|---|
| Servidor y mundo | Paper 26.1.2 con Java 25 | Arrancó localmente; Paper informa que 26.3 es cuatro releases más reciente. Build 74 es de julio de 2026 y se debe reevaluar antes de beta. |
| Entrada desde Bedrock | Geyser, Floodgate y ViaVersion | Geyser emula Java 26.3 y ViaVersion lo conecta con Paper 26.1.2; falta probarlo en móvil. |
| Grupos y permisos | LuckPerms | Mantener rangos de comunidad separados de permisos de staff. No procesa compras. |
| Comandos y economía básica | EssentialsX | Que sea el único dueño del saldo y no duplique recompensas. |
| Habilidades, equipo y criaturas | RPGSkills | El arranque local produjo errores y excepciones; queda bloqueado hasta que el proveedor lo corrija. Su cobertura, misiones, pack de recursos y juego en Bedrock siguen sin probarse. |
| Terrenos protegidos | GriefPrevention3D | Seguridad, permisos y persistencia. |
| Misiones narrativas propias | Citizens y BetonQuest | Ambos plugins cargaron localmente, pero falta crear y jugar una misión Goldcraft. Citizens es un snapshot fijado por hash. |
| Registro con contraseña | AuthMe 6.0.1 | `/register`, `/login`, sesiones, contraseñas y convivencia con Floodgate. Solo staging privado. |

RPGSkills 1.0.20 declara 26.1.2, pero falló durante la prueba local. Citizens + BetonQuest 3.2.0 cargaron en un perfil y volumen separados; eso todavía no demuestra que las misiones de Goldcraft puedan configurarse ni jugarse. Geyser emula Java 26.3 y necesita ViaVersion para este backend. Paper 26.1.2 build 74 es el último estable de esa rama que encontramos (6 de julio de 2026); Paper informa que 26.3 es cuatro versiones estables posterior. Antes de beta revisaremos si esta versión antigua sigue siendo adecuada. Consulta el [stack vigente](docs/architecture/ESSENTIAL_PLUGIN_STACK_2026-12-15.md), el [informe de pruebas locales](docs/ops/LOCAL_STAGING_VALIDATION_2026-12-15.md) y el [manifiesto](deploy/oci/staging/plugins.manifest.json).

## Estado del proyecto

| Estado | Qué significa |
|---|---|
| ✅ Fundación y alcance definidos | La visión, las reglas principales y lo que queremos incluir en el primer lanzamiento están documentados. |
| ✅ Base para el staging en Docker | Compose, versiones, hashes, datos persistentes y perfiles de evaluación están preparados en el repositorio. |
| 🟡 Oracle aún sin configurar | La VM solo se crea tras verificar en la cuenta del propietario región de inicio, cuota A1 disponible, capacidad y costo USD 0. Este entorno no puede consultar la tenancy. |
| 🟡 Pruebas técnicas pendientes | Paper arrancó en Docker local. Faltan Oracle, clientes Java/Bedrock, login real, misiones, progresión, rendimiento, backups y restauración. RPGSkills está bloqueado y el escaneo Trivy de la imagen encontró vulnerabilidades críticas y altas. |
| ⏳ Desarrollo y beta futuros | El servidor de juego y sus sistemas todavía no están construidos. |

La configuración está preparada, pero **no se ha creado infraestructura OCI ni hay un servidor abierto para jugar**. Además de comprobar que todos los recursos sean Always Free y cuesten USD 0, primero hay que resolver las vulnerabilidades críticas de la imagen y revisar las altas. Si falta capacidad, cuota o evidencia, no se crea la VM.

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
7. [Los plugins considerados y sus límites](docs/architecture/ESSENTIAL_PLUGIN_STACK_2026-12-15.md)
8. [Índice de toda la documentación](docs/README.md)

El [registro de decisiones](docs/adr/DECISIONS.md), los [riesgos](docs/security/RISKS_AND_ASSUMPTIONS.md), la [privacidad](docs/security/DATA_AND_PRIVACY.md) y los [planes de operación y pruebas](docs/ops/OCI_STAGING_PLAN.md) contienen detalles para cuando quieras profundizar.

## Trabajar con Codex

Este repositorio está preparado para que otra persona pueda continuar el proyecto con Codex:

1. Abre o clona este repositorio de GitHub en Codex.
2. Pídele que empiece por `AGENTS.md` y la [guía de trabajo para Codex](docs/governance/WORKFLOW_FOR_CODEX.md). Ahí encontrará el [Metamarco completo](docs/governance/METAMARCO_CANONICO.md), las reglas y el orden de lectura.
3. Antes de pedir una tarea, cuéntale qué resultado esperas. Codex debe explicar qué documentos o archivos cambió, qué comprobó y qué quedó pendiente.

El [roadmap](docs/backlog/ROADMAP.md) muestra la etapa actual; el [plan de staging](docs/ops/OCI_STAGING_PLAN.md) explica el siguiente paso y cuándo detenerse para no generar costos.
