# Métricas de éxito del MVP — baseline aprobado para evaluación beta

**Estado:** el propietario aprobó estos umbrales el 2026-12-13 como baseline inicial de evaluación beta. Son objetivos del proyecto, no benchmarks de la industria, resultados observados ni garantías de capacidad OCI.
**Ventana:** beta cerrada; el tamaño de muestra y la duración final deben acordarse antes de usar las métricas para una decisión de lanzamiento.

## Cuadro de métricas

| Dimensión | Definición | Método y ventana | Umbral aprobado | Justificación del baseline (criterio del proyecto) | Segmentación / cautela |
|---|---|---|---|---|---|
| Activación | Porcentaje de jugadores nuevos que completan orientación, llegan a la primera zona y completan el primer objetivo en su primera sesión | Cohorte de primeras conexiones válidas; medir dentro de 30 minutos del primer ingreso | ≥70% | La mayoría debería llegar al primer objetivo en su sesión inicial; medir legibilidad del inicio | Separar Java y Bedrock; reportar n y sesiones interrumpidas |
| Retención D1 | Jugador vuelve a conectar entre 24 y 48 horas después de su primera sesión | Cohorte por fecha de primera sesión; ventana D1 [24h, 48h) | ≥25% | Señal inicial de que una parte relevante del grupo quiere continuar al día siguiente | Segmentar por edición y plataforma cuando el tamaño permita interpretarlo |
| Retención D7 | Jugador vuelve durante la ventana [7d, 8d) desde su primera sesión | Cohorte; ventana D7 explícita | ≥12% | Señal semanal temprana de retorno; se interpreta junto con muestra y actividad | No comparar cohortes con distinto tiempo de observación |
| Retención D30 | Jugador vuelve durante [30d, 31d) desde su primera sesión | Cohorte; ventana D30 explícita | ≥5% | Objetivo inicial de retorno mensual una vez madure la cohorte | Solo evaluar cuando toda la cohorte haya completado 30 días |
| Actividad | Días distintos con una sesión Survival por jugador activado, en una semana completa | Agregado por jugador y semana desde activación; definir detección de AFK antes de instrumentar | Mediana ≥2 días por semana | Comprueba recurrencia semanal sin depender solo del recuento de conexiones | Separar Java/Bedrock y jugadores nuevos/recurrentes |
| Concurrencia de prueba | Jugadores simultáneos sostenidos durante una carga controlada de beta | Prueba de 60 minutos con 25 jugadores simultáneos como carga candidata | Completar prueba sin caída ni corrupción de datos | Cohorte técnica inicial para observar contención en un entorno controlado; no predice capacidad final | **No es capacidad esperada de OCI ni límite comercial**; reportar mezcla Java/Bedrock y revisar tamaño tras definición de beta/costo |
| Rendimiento | Porcentaje de intervalos de 1 minuto con TPS ≥19 y MSPT p95 ≤45 ms bajo la carga candidata | Telemetría de Paper/spark durante la prueba de concurrencia | Cumplir en ≥95% de los intervalos medidos | Margen de proyecto respecto al presupuesto de 50 ms por tick para evitar aceptar lag sostenido | Separar por mezcla de clientes Java/Bedrock cuando la prueba lo permita; depende de versión, hardware, plugins y carga reales |
| Estabilidad de sesión | Porcentaje de sesiones que terminan sin cierre forzado atribuible al servidor o sus plugins | Sesiones completas durante 30 días de beta; excluir salidas voluntarias y reinicios anunciados; clasificar incidente antes de atribuir causa | ≥99% | Limitar a una de cada cien sesiones las terminaciones forzadas como tolerancia inicial de beta | Segmentar Java/Bedrock y registrar causa, versión y número de sesiones |
| Disponibilidad beta | Tiempo de servicio disponible dentro de ventanas de juego anunciadas, excluyendo mantenimiento anunciado | Sonda de conexión durante 30 días de beta | ≥99% | Umbral simple para una beta anunciada; el calendario de servicio debe fijarse antes de medir | Informar por endpoint Java/Bedrock cuando sea posible; acordar ventanas y política de mantenimiento |
| Crossplay funcional | Recorridos críticos completados en plataformas Java y Bedrock soportadas | Matriz de prueba: acceso, orientación, progreso, misión, economía y mazmorra; por cliente/dispositivo acordado | 100% de los casos críticos acordados pasan; registrar y resolver defectos que bloqueen el recorrido | Un bloqueo en cualquiera de los recorridos críticos contradice el requisito de producto compartido | El conjunto de dispositivos y versiones se aprueba en fase de verificación técnica |
| Integridad de recompensas | Duplicaciones confirmadas de moneda/objetos/recompensas en recorridos de prueba | Pruebas de repetición, desconexión y concurrencia; conteo de incidentes confirmados | 0 duplicaciones confirmadas | Una duplicación confirmada puede dañar economía/progresión; no se acepta en recorridos de beta | Registrar recorrido y edición Java/Bedrock; un solo hallazgo bloqueante requiere corregir y repetir prueba |

## Reglas de interpretación

- Publicar numerador, denominador, periodo, cohorte y segmentación; no ocultar muestras pequeñas. Si no hay muestra suficiente para una inferencia útil, declarar el resultado **inconcluso**, no aprobado.
- Los umbrales aprobados no deben cambiarse retrospectivamente para declarar éxito. Cualquier ajuste debe registrarse antes de iniciar la beta.
- La medición futura debe usar datos agregados y minimizar datos personales. Identificador seudónimo, consentimiento/base aplicable, retención y telemetría requieren diseño de privacidad antes de instrumentar.
- La carga de 25 jugadores y los umbrales de rendimiento y estabilidad son objetivos de evaluación aprobados, no benchmarks, predicción de rendimiento ni compromiso de servicio.
- Revisión legal de monetización y de tratamiento de cuentas/datos sigue separada y pendiente.

## Preparación pendiente antes de medir

1. Acordar ventanas y horario de beta para disponibilidad.
2. Definir muestra mínima y cohortes válidas para retención.
3. Acordar plataformas/clientes concretos para la matriz Java/Bedrock después de la verificación técnica.
