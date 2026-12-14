# ADR-001: RPGCore como capa de orquestación

**Estado:** Aceptada por el propietario — 2026-12-13

## Contexto

El brief original asignaba a RPGCore módulos de personaje, progresión, grupos, gremios, mazmorras, eventos, UX Bedrock y analítica. Esas responsabilidades se solapan con plugins de terceros propuestos. El propietario quiere que RPGCore coordine únicamente, para evitar reconstruir capacidades existentes y sobreingeniería.

## Decisión

RPGCore será una capa delgada de adaptadores e integración que orquesta flujos ya ofrecidos por plugins seleccionados. No poseerá estado de juego ni implementará habilidades, economía, misiones, personajes, grupos, mazmorras, eventos, interfaz Bedrock o analítica. Si una capacidad necesaria no está cubierta, se pausa la implementación para evaluar un plugin existente o ajustar el alcance. Cualquier desarrollo propio fuera de RPGCore requeriría aprobación separada y evidencia de que las alternativas existentes no cubren la necesidad.

## Consecuencias

### Positivas

- Reduce duplicación de sistemas, dependencias y mantenimiento propio.
- Mantiene las capacidades de juego en los plugins que las proveen.
- Facilita sustituir una integración sin migrar un dominio propio de RPGCore.

### Negativas y mitigaciones

- Las APIs pueden no ofrecer el flujo o los límites necesarios. En fase 2 se registran candidatos y contratos pendientes; las pruebas se reservan para fase 4.
- Las integraciones crean acoplamiento entre versiones. Mantener adaptadores mínimos, fijar versiones verificadas y documentar degradación y fallos antes de implementación.
- Si no existe componente adecuado para una necesidad aceptada, escalar la decisión antes de escribir una función propia.

## Referencias

- [Brief maestro](../PRODUCT_BRIEF.md), actualizado a v0.4.
- [Dominio y alcance](../product/DOMAIN_AND_MVP.md).
- Decisión del propietario, recibida el 2026-12-13.
