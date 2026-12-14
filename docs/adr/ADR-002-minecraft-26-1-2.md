# ADR-002: Objetivo Minecraft Java/Paper 26.1.2

**Estado:** Supersedida por [ADR-004](ADR-004-baseline-y-stack-esencial-26-3.md) el 2026-12-14. Se conserva como registro histórico de la decisión anterior.

## Contexto

Se necesita un objetivo único para la revisión documental de versiones. No existe todavía servidor ni una combinación de plugins instalada. La elección de un número de versión no valida Geyser, clientes Bedrock, plugins ni capacidad de OCI.

## Decisión

Usar Minecraft Java Edition 26.1.2 y Paper 26.1.2 como línea base documental. La elección prioriza versiones estables declaradas de EssentialsX 2.22.0 y BetonQuest 3.2.0, que cubren utilidades/economía y misiones. Paper publica la API 26.1.2 Build 74 estable; el artefacto exacto y su hash se fijarán antes del staging de fase 4. Paper requiere Java 25 para Minecraft 26.1 y posteriores.

## Consecuencias

### Positivas

- Alinea la línea base con soporte estable declarado para EssentialsX 2.22.0 y BetonQuest 3.2.0.
- Mantiene un único objetivo de servidor para el backlog y la validación posterior.

### Negativas y mitigaciones

- Geyser emula actualmente un cliente Java 26.3; para conectarlo a Paper 26.1.2 su guía indica instalar ViaVersion en el backend. Esta capa agrega riesgo de protocolo y debe probarse junto a Floodgate y los clientes reales en fase 4.
- Algunos proveedores solo declaran soporte para la familia 26.1, no para el hotfix 26.1.2 de forma explícita. Mantener esos casos señalados en la matriz y no tratarlos como compatibilidad probada.
- Los builds cambian. Paper API Build 74 es una observación documental, no un artefacto de servidor fijado; registrar versión, hash y configuración al preparar staging.

## Referencias

- [API Paper 26.1.2 Build 74](https://jd.papermc.io/paper/26.1.2/), consultada el 2026-12-13.
- [Requisitos Java de Paper](https://docs.papermc.io/paper/getting-started/), consultados el 2026-12-13.
- [Minecraft Java Edition 26.1.2](https://www.minecraft.net/es-es/article/minecraft-java-edition-26-1-2), consultado el 2026-12-13.
- [EssentialsX 2.22.0](https://github.com/EssentialsX/Essentials/releases) y [BetonQuest 3.2.0](https://hangar.papermc.io/BetonQuest/BetonQuest/versions/), consultados el 2026-12-13.
- [Soporte de versiones de Geyser](https://geysermc.org/wiki/geyser/supported-versions/), consultado el 2026-12-13.
- [ViaVersion 5.13.0](https://hangar.papermc.io/ViaVersion/ViaVersion/versions/5.13.0/), consultado el 2026-12-13.
