# PROYECTO MINECRAFT NETWORK LATAM
## Brief maestro de producto y negocio

**Versión:** 0.7
**Estado:** Planificación estratégica  
**Mercado inicial:** Chile  
**Expansión:** México y posteriormente Latinoamérica  
**Plataformas:** Minecraft Java + Bedrock  
**Dispositivos:** PC, Android e iOS  
**Modalidad principal:** Survival RPG con elementos MMORPG  
**Infraestructura inicial:** Oracle Cloud Infrastructure  
**Modelo comercial:** Network de Minecraft con monetización cosmética y comunidad.

**Revisión 0.7 (2026-12-15):** actualiza la línea base técnica a Paper 26.1.2/Java 25 por compatibilidad declarada de las versiones fijadas de RPGSkills, EssentialsX y BetonQuest. Añade ViaVersion para conectar Bedrock por Geyser. Esta revisión no certifica compatibilidad integrada; ver [ADR-006](adr/ADR-006-paper-26-1-2-plugin-compatibility.md) y [stack fijado](architecture/ESSENTIAL_PLUGIN_STACK_2026-12-15.md).

**Revisión 0.6 (2026-12-14):** amplía la propuesta de rangos, cosméticos, pase de temporada y colaboraciones con creadores; registra el conflicto entre permitir Java sin licencia oficial y las Usage Guidelines de Minecraft. AuthMe puede ofrecer `/register` y `/login`, pero no se selecciona ni se instala: faltan resolver política de acceso y compatibilidad exacta con Paper 26.3. Ver [monetización y colaboraciones](product/MONETIZATION_AND_CREATOR_PROGRAM.md) y [opciones de acceso](security/PLAYER_AUTHENTICATION_OPTIONS.md).

**Revisión 0.5 (2026-12-14):** actualiza la línea base documental a Paper 26.3/Java 25 y reduce el stack inicial a las capacidades indispensables. RPGSkills queda como candidato preferido para validar como posible sustituto de AuraSkills + MythicMobs; se mantienen por separado NPC/misiones narrativas y protección de parcelas mientras su cobertura y compatibilidad no se demuestren. El detalle, solapamientos y riesgos están en el [stack esencial](architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md). No se instalaron ni probaron plugins.

---

# 1. VISIÓN DEL PROYECTO

Construir una network de Minecraft orientada al mercado latinoamericano, que combine un mundo Survival RPG persistente con minijuegos, eventos, experiencias sociales y contenido cooperativo.

No queremos competir únicamente por tener más modalidades que otros servidores.

Queremos construir una comunidad reconocible, con una experiencia principal diferenciada y diferentes formas de participar.

El producto tendrá una estructura de tres niveles:

1. **Adquisición:** minijuegos, eventos, actividades sociales y experiencias rápidas.
2. **Retención:** Survival RPG, progresión, mazmorras, economía y gremios.
3. **Monetización:** membresías, cosméticos, personalización y productos digitales.

La idea es que una persona pueda entrar inicialmente para jugar una partida rápida con sus amigos y terminar interesándose por nuestro mundo Survival RPG.

La network debe funcionar como un ecosistema, no como un conjunto de servidores desconectados.

# 2. MODELO DE NEGOCIO

## 2.1. Propuesta de valor

Un ecosistema de Minecraft accesible desde PC y dispositivos móviles, donde los jugadores pueden:

- Construir y sobrevivir en un mundo persistente.
- Desarrollar personajes mediante habilidades y progresión RPG.
- Explorar zonas y descubrir secretos.
- Participar en mazmorras y derrotar jefes.
- Comerciar y desarrollar una economía.
- Formar grupos y gremios.
- Competir en minijuegos.
- Participar en eventos.
- Personalizar su identidad dentro de la comunidad.

## 2.2. Público objetivo

Público principal: jugadores hispanohablantes de aproximadamente 16 a 28 años.

Segmentos comerciales:

- Jugadores de Survival y RPG.
- Jugadores de PvP y minijuegos.
- Grupos de amigos.
- Jugadores de Minecraft Bedrock móvil.
- Jugadores que buscan comunidades estables.
- Creadores pequeños y medianos de contenido Minecraft.

Se distinguirá entre usuarios, jugadores activos y compradores. No se asumirá que todos los jugadores tienen capacidad o intención de gastar dinero.

## 2.3. Mercados

### Chile: lanzamiento

Ventajas:
- Participación directa del fundador.
- Mayor facilidad para construir la comunidad inicial.
- Posibilidad de organizar betas y actividades.
- Concentración de esfuerzos comerciales.

### México: expansión

Se incorporará después de validar el producto en Chile.

La expansión debe aprovechar la misma cuenta, mundo principal, economía y comunidad.

No se abrirá una segunda infraestructura regional de juego hasta que los datos de latencia y concurrencia lo justifiquen.

---

# 3. ARQUITECTURA DE MODALIDADES

La network tendrá tres grandes categorías.

## 3.1. Modalidad principal: Survival RPG

Será el producto central y la principal diferenciación de marca.

Características:

- Mundo persistente.
- Construcción y supervivencia.
- Protección de terrenos.
- Economía.
- Habilidades.
- Progresión.
- Equipamiento personalizado.
- Misiones.
- NPC.
- Criaturas y jefes.
- Mazmorras.
- Grupos y gremios.
- Eventos del mundo.

El objetivo es que los jugadores desarrollen una relación prolongada con su personaje y con el mundo.

## 3.2. Minijuegos

Los minijuegos serán el principal complemento para adquisición y actividad social.

Su función no será sustituir el Survival RPG, sino proporcionar experiencias más rápidas y accesibles.

Categorías que se evaluarán:

### Minijuegos competitivos

- BedWars.
- SkyWars.
- Duels.
- Spleef.
- Parkour competitivo.
- PvP por equipos.

### Minijuegos casuales

- Hide and Seek.
- Murder Mystery.
- Build Battle.
- Juegos de supervivencia por rondas.
- Carreras y desafíos.
- Party Games.

### Actividades sociales

- Parkour permanente.
- Concursos de construcción.
- Eventos comunitarios.
- Torneos.
- Actividades temporales.
- Competiciones entre gremios.

No se implementarán todas estas modalidades.

La selección definitiva dependerá de demanda, diferenciación, costo de desarrollo, concurrencia y compatibilidad Java/Bedrock.

## 3.3. Eventos y temporadas

Los eventos conectarán las modalidades.

Ejemplos:

- Torneos de minijuegos.
- Eventos de jefes.
- Festivales de temporada.
- Competiciones de gremios.
- Desafíos de construcción.
- Eventos de exploración.
- Recompensas por participación.

Los eventos serán una herramienta recurrente de reactivación de jugadores.

---

# 4. ESTRATEGIA DE LANZAMIENTO

No queremos retrasar el lanzamiento por intentar construir una network gigantesca.

La estrategia será progresiva.

## Fase A: lanzamiento inicial

Contenido:

- Lobby.
- Survival RPG.
- Primera zona de aventura.
- Habilidades.
- Economía.
- NPC y misiones.
- Primera mazmorra.
- Un parkour social o actividad rápida.
- Eventos programados.

El parkour y las actividades sociales son una forma económica de ofrecer algo adicional sin desarrollar un minijuego complejo.

No lanzaremos una colección de modalidades competitivas incompletas.

## Fase B: consolidación

Cuando el Survival tenga jugadores recurrentes y una operación estable:

- Primer minijuego competitivo.
- Sistema de grupos.
- Torneos.
- Eventos recurrentes.
- Sistema de cosméticos.
- Mayor variedad de actividades sociales.

El primer minijuego deberá elegirse mediante datos de demanda y pruebas con nuestra comunidad.

BedWars, Duels y Hide and Seek serán candidatos iniciales, no decisiones definitivas.

## Fase C: network ampliada

Después de demostrar retención y capacidad operativa:

- Segunda y tercera modalidad competitiva.
- Sistema de temporadas.
- Clasificaciones.
- Matchmaking.
- Eventos especiales.
- Nuevas mazmorras.
- Gremios avanzados.
- Nuevos mundos.

## Criterio de paso entre fases

No se abrirán nuevas modalidades solo porque estén terminadas técnicamente.

Antes de ampliar se comprobará:

- Retención del Survival.
- Actividad diaria.
- Concurrencia.
- Estabilidad.
- Participación comunitaria.
- Capacidad de moderación.
- Ingresos y costos operativos.

---

# 5. FUNNEL DE ADQUISICIÓN Y CONVERSIÓN

El servidor debe permitir que un jugador nuevo se convierta en miembro recurrente de la comunidad.

Flujo previsto:

**Descubrimiento**
- TikTok.
- YouTube Shorts.
- Creadores.
- Directorios.
- Recomendaciones.

↓

**Primera conexión**
- Lobby atractivo.
- Tutorial breve.
- Acceso sencillo.
- Actividad inmediata.

↓

**Primera experiencia**
- Minijuego.
- Parkour.
- Evento.
- Supervivencia.

↓

**Vinculación comunitaria**
- Discord.
- Amigos.
- Grupos.
- Eventos.
- Identidad del servidor.

↓

**Retención**
- Survival RPG.
- Progresión.
- Mazmorras.
- Gremios.
- Economía.

↓

**Monetización**
- Cosméticos.
- Membresías.
- Personalización.
- Pases de temporada.

La monetización no debe interrumpir la experiencia inicial ni obligar a comprar para progresar.

---

# 6. SISTEMAS DEL SURVIVAL RPG

## 6.1. Survival

- Mundo persistente.
- Construcción.
- Exploración.
- Recolección.
- Agricultura.
- Pesca.
- Minería.
- Protección.
- Homes y warps.
- Economía.

## 6.2. Progresión

RPGSkills es el candidato preferido para validar como sistema agrupado de habilidades, equipo y criaturas. Si no satisface el diseño o el recorrido crossplay, usar AuraSkills para progresión y MythicMobs para encuentros, sin sumar ambos diseños automáticamente.

Categorías:

- Minería.
- Combate.
- Defensa.
- Agricultura.
- Pesca.
- Tala.
- Especializaciones futuras.

RPGCore solo coordinará la integración entre plugins y orquestará sus flujos existentes. No implementará habilidades, progreso, desbloqueos ni otras funciones de juego propias.

Las clases tradicionales todavía requieren diseño.

## 6.3. Objetos

Para el primer lanzamiento se priorizarán objetos vanilla y contenido que no dependa de un pipeline pagado. RPGSkills es candidato para aportar equipo del plugin si supera la validación de pack Java/Bedrock. Nexo queda fuera del stack esencial hasta que exista una necesidad aprobada que justifique su costo y conversión.

- Armas.
- Armaduras.
- Herramientas.
- Consumibles.
- Materiales.
- Objetos especiales.
- Coleccionables.
- Cosméticos.

## 6.4. Enemigos y jefes

RPGSkills es el candidato preferido para validar criaturas y raids junto a la progresión. MythicMobs será alternativa si el candidato no permite producir los encuentros requeridos; no se sumarán por defecto.

- Criaturas.
- Habilidades.
- Ataques.
- Jefes.
- Fases.
- Botines.

## 6.5. Misiones

Se requiere un sistema existente que permita configurar misiones narrativas propias y NPC. RPGSkills incluye misiones ligadas a NPC tras encontrar botín de estructuras, pero no se ha confirmado que permita autorar la cadena narrativa de Goldcraft. Citizens + BetonQuest son la ruta candidata de respaldo; la compatibilidad de un build estable de BetonQuest con 26.3 requiere resolver antes de beta.

Se incluirán misiones principales, secundarias, diarias, semanales y de exploración.

## 6.6. Economía

- Moneda principal.
- Tiendas de jugadores.
- Comerciantes.
- Materiales de fabricación.
- Recompensas.
- Mercado de objetos.

EssentialsX Core será el proveedor candidato único del saldo y comandos comunes. Sus trade signs permiten comercio básico con existencias definidas. VaultUnlocked se añadirá solo si el plugin de misiones necesita la API Vault para recompensas. QuickShop-Hikari se difiere mientras el comercio básico cubra el recorrido inicial; una interfaz avanzada requerirá una necesidad concreta.

## 6.7. Social

- Amigos.
- Grupos.
- Gremios.
- Chat.
- Eventos.
- Comercio.
- Expediciones.

Los sistemas sociales y de contenido se cubrirán con plugins existentes cuando se aprueben. RPGCore no incorporará funcionalidades de juego propias.

---

# 7. MAZMORRAS

Las mazmorras serán un pilar central del producto.

Su objetivo es ofrecer contenido cooperativo estructurado y dar propósito a la progresión.

## Primera mazmorra: Ruinas Antiguas

Contenido objetivo:

- Tres zonas explorables.
- Cuatro tipos de enemigos.
- Dos encuentros especiales.
- Un jefe con tres fases.
- Dos acertijos.
- Recompensas.
- Equipamiento exclusivo.
- Misiones relacionadas.

## Futuras mazmorras

1. Nido de las Profundidades.
2. Fortaleza Maldita.
3. Mazmorras Legendarias.

## Arquitectura

Primera etapa: mazmorra pública y controlada.

Etapa posterior: instancias privadas por grupo.

Grupos iniciales de uno a cuatro jugadores.

Se priorizará el botín individual y la compatibilidad con controles móviles.

---

# 8. CROSSPLAY JAVA + BEDROCK

El mundo será único y compartido.

Componentes:

- Paper.
- Geyser.
- Floodgate.

Se admitirán clientes Java y Bedrock, incluyendo Windows, Android e iOS.

## Pipeline de recursos

Los recursos vanilla serán la base inicial. No se incorporarán Nexo, Scaffolding/ScaffoldingExtension ni un conversor como dependencias de lanzamiento. Si RPGSkills requiere su pack beta, se medirá su entrega y legibilidad en Java y Bedrock antes de decidir. Para futuras necesidades de recursos se priorizará una alternativa gratuita y desarrollo propio seguirá siendo el último recurso.

## Reglas de diseño

- Interfaces táctiles.
- Combate comprensible.
- Mecánicas accesibles.
- Objetos visualmente reconocibles.
- Inventarios probados.
- Compatibilidad de entidades.
- Sin depender exclusivamente de funciones Java.

El PvP competitivo se validará especialmente por diferencias de controles y latencia.

---

# 9. MINIJUEGOS: ARQUITECTURA TÉCNICA

No todos los minijuegos deben ejecutarse en el mismo proceso que el Survival.

La arquitectura evolucionará progresivamente.

## Etapa inicial

Un único servidor Paper con:

- Lobby sencillo.
- Survival RPG.
- Actividades sociales básicas.

## Etapa de expansión

Se incorporará Velocity como proxy.

Arquitectura:

Velocity
├── Lobby
├── Survival RPG
├── Minigames
│   ├── BedWars
│   ├── Duels
│   └── Party Games
└── Servicios compartidos

Los servidores podrán ejecutarse en procesos independientes.

Esto permitirá:

- Separar cargas.
- Reiniciar modalidades.
- Escalar minijuegos individualmente.
- Administrar matchmaking.
- Mantener el Survival aislado de las partidas.

Los jugadores compartirán identidad y comunidad, pero cada modalidad tendrá su propio estado de juego.

La economía y progresión entre modalidades se diseñarán cuidadosamente para evitar exploits.

---

# 10. STACK TECNOLÓGICO

## Infraestructura

- Oracle Cloud Infrastructure.
- Ubuntu Server.
- Java runtime compatible.
- Paper.
- Geyser.
- Floodgate.
- Persistencia proporcionada por los plugins seleccionados; no añadir PostgreSQL separado sin una necesidad técnica.
- spark incluido con Paper.
- Backups externos.

## Plugins principales

| Componente | Responsabilidad |
|---|---|
| Paper 26.3 / Java 25 | Motor; build exacto a fijar en fase 4 |
| Geyser + Floodgate | Crossplay Bedrock; sin ViaVersion con backend 26.3 |
| LuckPerms | Permisos globales |
| EssentialsX Core | Comandos, economía, signos de comercio básico y único proveedor candidato del saldo |
| RPGSkills (candidato preferido) | Evaluar como sustituto de AuraSkills + MythicMobs; no duplicar capacidades |
| Citizens + BetonQuest (condicionales) | NPC y misiones narrativas si RPGSkills no permite configurar las del MVP |
| GriefPrevention3D (candidato condicionado) | Claims personales/administrativas; revisar fork, permisos y migración en 26.3 |
| VaultUnlocked (condicional) | Puente API si el plugin de misiones necesita Vault para recompensas |

El resto de herramientas del stack, reemplazos y puertas de validación están en el [stack esencial](architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md). Paper ya incluye spark. No se desarrollará RPGCore hasta que una integración concreta lo necesite; en tal caso solo coordinará plugins existentes.

## RPGCore

Plugin propio en Java, limitado a adaptadores e integración entre los plugins elegidos.

RPGCore no será propietario de personajes, habilidades, economía, misiones, NPC, grupos, gremios, mazmorras, eventos, interfaz Bedrock ni analítica de juego. No duplicará capacidades existentes ni añadirá funciones de juego. Toda integración futura deberá tener un contrato y un motivo documentado; la compatibilidad de APIs está pendiente de investigación y prueba.

## Minijuegos

Los plugins concretos se elegirán al entrar en la fase de expansión.

No se instalará una colección de plugins de minijuegos sin antes decidir qué modalidades aportan valor comercial.

---

# 11. MONETIZACIÓN

Modelo comercial basado en compras voluntarias. La entrada al mundo y la aventura principal no deben depender de comprar una membresía, pase o servicio fuera de Minecraft. La selección de productos, precios, calendario y plataforma de pago sigue pendiente.

## Rangos de apoyo y membresías

Pueden ofrecer un rango social visible, etiqueta, personalización, cosméticos y comodidades no competitivas. Un rango comprado no entrega permisos de construcción, moderación, administración, economía ventajosa o progresión acelerada.

## Cosméticos

- Partículas.
- Mascotas visuales.
- Títulos.
- Efectos.
- Animaciones.
- Decoraciones.
- Apariencias.

## Pases de temporada

Propuesta de pase de temporada o pase de batalla con desafíos por jugar, participar en eventos y completar objetivos. Se evaluará una ruta gratuita y otra premium opcional; las recompensas de pago serán cosméticas. La historia principal, el poder y la economía no se bloquearán detrás de un pago. Precio, duración, caducidad, sistema de puntos y premios se decidirán antes de implementarlo.

## Minijuegos

Oportunidades de monetización:

- Cosméticos de lobby.
- Celebraciones de victoria.
- Efectos de eliminación.
- Emotes.
- Animaciones.
- Estadísticas visuales.
- Personalización de perfiles.

## Survival RPG

- Cosméticos de personaje.
- Efectos visuales.
- Decoraciones.
- Mascotas cosméticas.
- Títulos.
- Personalización de hogares.

## Reglas

No venderemos poder competitivo.

No venderemos ventajas que rompan la economía.

No obligaremos a comprar para progresar.

Los objetos visuales no imitarán capas oficiales de Minecraft. Si se usa moneda virtual, no tendrá valor externo, retiro ni transferencia a otros servidores. Se informarán precios y contenido antes de comprar y se mantendrá historial de compras.

Las compras deberán respetar las [reglas comerciales vigentes de Minecraft](https://www.minecraft.net/en-us/usage-guidelines) y la normativa aplicable en los mercados objetivo. La propuesta completa, rangos, roles y asuntos abiertos están en [monetización y colaboraciones](product/MONETIZATION_AND_CREATOR_PROGRAM.md); no se ha elegido tienda ni plugin para vender o entregar estos productos.

---

# 12. ESTRATEGIA DE MARKETING

## Canales

- TikTok.
- YouTube Shorts.
- Discord.
- Creadores pequeños.
- Colaboraciones con YouTubers y streamers.
- Directorios.
- Comunidades Minecraft.
- Referidos.

## Colaboración con creadores

Se propone invitar a creadores de Minecraft cuyo público encaje con Goldcraft. Durante una colaboración acordada, pueden recibir un rol visual de **Creador Goldcraft**, cosméticos o acceso pactado a eventos. Ese rol no concede comandos de staff ni poder en el Survival. Un código o enlace de campaña podría medir visitas, primeras conexiones y retorno, con recolección mínima de datos.

No se han decidido pagos, comisiones, requisitos de audiencia ni duración. Cualquier promoción debe declarar claramente el patrocinio, pago, producto gratuito u otra relación y cumplir las reglas aplicables a público de todas las edades. Ver [programa de creadores](product/MONETIZATION_AND_CREATOR_PROGRAM.md).

## Contenido

Survival:
- Construcciones.
- Progresión.
- Exploración.
- Objetos especiales.

Mazmorras:
- Jefes.
- Momentos cooperativos.
- Secretos.
- Recompensas.

Minijuegos:
- Partidas.
- Torneos.
- Desafíos.
- Momentos divertidos.

Eventos:
- Fechas especiales.
- Competiciones.
- Recompensas.
- Actividades comunitarias.

La estrategia de contenido debe mostrar gameplay real y no prometer modalidades que todavía no existen.

---

# 13. MÉTRICAS DE NEGOCIO

## Adquisición

- Nuevos jugadores.
- Fuente de adquisición.
- Conversiones de visitas a conexiones.
- Invitaciones y referidos.

## Actividad

- DAU.
- WAU.
- MAU.
- Concurrencia máxima.
- Horas jugadas.
- Participación por modalidad.

## Retención

- D1.
- D7.
- D30.
- Retorno por modalidad.
- Actividad de grupos.
- Participación en eventos.

## Monetización

- Conversión a compradores.
- Ingreso promedio por comprador.
- ARPPU.
- Ingreso recurrente.
- Distribución de compras.
- Costos de procesamiento.
- Ingresos netos.

## Salud de la network

- TPS.
- MSPT.
- Latencia.
- Errores.
- Disponibilidad.
- Reportes de usuarios.
- Incidentes de seguridad.

No confundiremos cuentas registradas con jugadores simultáneos.

---

# 14. INFRAESTRUCTURA Y ESCALABILIDAD

## Primera etapa

Oracle Cloud Infrastructure.

Región candidata: Chile Central.

Configuración inicial a evaluar:

- Ampere A1.
- 2 OCPU.
- 12 GB RAM.
- Ubuntu.
- Paper.
- Geyser.
- Floodgate.
- PostgreSQL.

La disponibilidad de recursos Always Free no está garantizada.

Se realizará una prueba de carga antes de establecer la capacidad comercial.

## Expansión

Cuando sea necesario:

- Velocity.
- Lobby independiente.
- Survival independiente.
- Backend de minijuegos.
- PostgreSQL compartido o servicios de persistencia.
- Backups externos.
- Observabilidad centralizada.

No se desplegarán dos nodos regionales de juego para intentar garantizar 40 ms a Chile y México. La arquitectura debe priorizar la coherencia de un mundo autoritativo y medir las latencias reales.

---

# 15. SEGURIDAD Y OPERACIONES

- Firewall restrictivo.
- SSH mediante llaves.
- Permisos mínimos.
- Backups automáticos.
- Pruebas de restauración.
- Logs.
- Monitoreo.
- Anticheat evaluado.
- Protección contra duplicación.
- Moderación.
- Procedimientos de rollback.
- Pruebas de actualizaciones.

Las configuraciones se mantendrán versionadas en Git.

Los cambios se probarán primero en staging.

---

# 16. ROADMAP

## Fase 0 — Fundación

- Documentar línea base y stack esencial.
- Mantener Git y preparar posteriormente backups restaurables.
- No instalar ni desplegar hasta fase 4.

## Fase 1 — Crossplay

- Geyser + Floodgate en Paper 26.3.
- Validar recorridos Java/Bedrock.
- Usar contenido vanilla inicialmente; pack RPGSkills solo si se elige y se valida.
- Pruebas Java/Bedrock.

## Fase 2 — Survival RPG

- Evaluar RPGSkills como opción agrupada para habilidades, equipo, criaturas y raids.
- Alternativa: AuraSkills + MythicMobs, sin apilarlos automáticamente con RPGSkills.
- Primera zona.
- Equipamiento.
- Progresión.

## Fase 3 — Narrativa y economía

- Citizens + BetonQuest solo si RPGSkills no cubre misiones configurables; resolver soporte de BetonQuest para 26.3.
- EssentialsX Core como único proveedor candidato de economía.
- VaultUnlocked solo si una integración requiere Vault.
- Validar un solo sistema de claims/grupos para proteger parcelas.
- Tutorial.

## Fase 4 — Mazmorras

- Ruinas Antiguas.
- Validar raids/encuentros del candidato seleccionado.
- Añadir MythicDungeons solo si se requieren instancias o party que el sistema elegido no cubra.
- Jefe.
- Recompensas.
- Expediciones.

## Fase 5 — Beta cerrada

- Pruebas Java.
- Pruebas Bedrock.
- Android.
- iOS.
- Rendimiento.
- Economía.
- Persistencia.

## Fase 6 — Lanzamiento

- Lobby.
- Survival RPG.
- Primera mazmorra.
- Actividad social básica.
- Discord.
- Web.
- Moderación.
- Métricas.
- Piloto de colaboraciones con creadores, con rol visual y divulgación del patrocinio; sin permisos administrativos.

## Fase 7 — Consolidación

- Eventos recurrentes.
- Comunidad.
- Membresías/rangos visuales y cosméticos, después de validar experiencia y reglas de compra.
- Programa de creadores y medición de campañas.
- Retención.
- Optimización.
- Validación comercial.

## Fase 8 — Primeros minijuegos

- Selección de modalidad.
- Backend independiente.
- Integración con Velocity.
- Pruebas de concurrencia.
- Matchmaking.
- Cosméticos.
- Torneos.

## Fase 9 — Network ampliada

- Nuevos minijuegos.
- Gremios avanzados.
- Nuevas mazmorras.
- Pase de temporada/batalla, si el equipo puede sostener desafíos, recompensas y soporte recurrentes.
- Temporadas.
- Expansión mexicana.
- Escalabilidad.

---

# 17. CRITERIOS PARA INCORPORAR NUEVAS MODALIDADES

Cada modalidad nueva debe responder a una necesidad concreta.

Preguntas obligatorias:

1. ¿Atrae un segmento nuevo de jugadores?
2. ¿Aumenta la retención?
3. ¿Permite jugar con amigos?
4. ¿Es viable con Java y Bedrock?
5. ¿Tiene suficiente demanda?
6. ¿Tiene potencial de monetización no pay-to-win?
7. ¿Podemos mantenerla sin descuidar el Survival?
8. ¿Justifica sus costos de infraestructura y desarrollo?

Si no aporta valor suficiente, no se desarrolla.

---

# 18. PRINCIPIOS FUNDAMENTALES

1. El Survival RPG es el producto central.
2. Los minijuegos son una herramienta de adquisición y retención.
3. Los eventos conectan todas las modalidades.
4. No desarrollar todo antes del lanzamiento.
5. No dividir la comunidad innecesariamente.
6. No sacrificar estabilidad por cantidad de funcionalidades.
7. Un único responsable por sistema.
8. Crossplay real desde el diseño.
9. Monetización justa.
10. Medir antes de escalar.
11. Priorizar retención sobre registros.
12. Desarrollar una marca, no solamente un servidor.

---

# 19. VISIÓN FINAL

Queremos construir una network de Minecraft reconocible en Latinoamérica.

Un lugar donde un jugador pueda entrar por una partida rápida, quedarse por sus amigos, desarrollar un personaje, explorar un mundo, participar en una mazmorra y formar parte de una comunidad.

El Survival RPG será nuestra identidad.

Los minijuegos serán una puerta de entrada.

Los eventos serán un mecanismo de actividad recurrente.

La comunidad será el principal activo comercial.

La tecnología permitirá crecer sin reconstruir el producto cada vez que incorporemos una modalidad.

**La prioridad no es lanzar la network más grande posible. Es construir una primera experiencia suficientemente buena para que los jugadores quieran regresar, invitar amigos y formar parte de ella.**
