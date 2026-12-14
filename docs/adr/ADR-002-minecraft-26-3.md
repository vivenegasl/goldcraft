# ADR-002: Objetivo Minecraft Java/Paper 26.3

**Estado:** Aceptada como objetivo de planificación por el propietario — 2026-12-13

## Contexto

Se necesita un objetivo único para la revisión documental de versiones. No existe todavía servidor ni una combinación de plugins instalada. La elección de un número de versión no valida Geyser, clientes Bedrock, plugins ni capacidad de OCI.

## Decisión

Usar Minecraft Java Edition 26.3 y Paper 26.3 como línea base documental. El catálogo oficial de Paper mostraba Build #277 como build estable al 2026-12-13. Paper declara Java 25 como requisito para 26.1 y posteriores. Volver a comprobar el build y las versiones de plugins antes de instalarlos en fase 4.

## Consecuencias

### Positivas

- Acota la búsqueda de soporte declarado por los proveedores.
- Geyser declara traducir clientes Java 26.3 y Bedrock 26.40–26.70 en la fecha de investigación.

### Negativas y mitigaciones

- Algunos proveedores solo ofrecen builds de desarrollo o aún no declaran 26.3 en su versión estable; registrar cada diferencia y bloquear la selección que no cumpla los requisitos.
- Los clientes Bedrock se actualizan de manera independiente. Revalidar su rango soportado antes de beta y mantener pruebas reales en fase 4.
- Los builds cambian. El Build #277 es una observación fechada, no un pin permanente; registrar hash y artefacto al crear staging.

## Referencias

- [Descargas oficiales de Paper](https://papermc.io/downloads/paper), consultadas el 2026-12-13.
- [Requisitos Java de Paper](https://docs.papermc.io/paper/getting-started/), consultados el 2026-12-13.
- [Minecraft Java Edition 26.3](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-3).
- [Soporte de versiones de Geyser](https://geysermc.org/wiki/geyser/supported-versions/), consultado el 2026-12-13.
