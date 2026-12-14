# Plan de evaluación de staging en OCI

**Estado:** propuesta documental, no autorizada como gasto ni desplegada. **Fecha de precios/fuentes:** 2026-12-13. La región Chile Central es candidata; no se consultó una tenancy ni sus cuotas.

## Diseño mínimo propuesto

- Una máquina aislada, un proceso Paper 26.3 sobre Java 25 como línea base documental; sin Velocity ni separación de servicios.
- Un compartimento de staging, red y reglas independientes, cuentas sintéticas y mundos/progreso ficticios.
- Instalar solo artefactos aprobados y fijados del [stack esencial](../architecture/ESSENTIAL_PLUGIN_STACK_2026-12-14.md) para comprobar Java/Bedrock mediante Geyser/Floodgate/Paper 26.3. ViaVersion solo se añade si se aprueba soporte para otros clientes Java. Esto corresponde a fase 4, no a la fase documental.
- No conectar pagos, Discord, correo, APIs públicas, cuentas reales ni producción. Evitar RCON público y bases de datos accesibles desde Internet.

## Región, cuotas y límites Always Free

OCI indica que los recursos Always Free deben crearse en la región de inicio de la tenancy y que A1 puede no estar disponible temporalmente por falta de host. La documentación de Always Free lista 1.500 OCPU-horas y 9.000 GB-horas/mes, equivalente a 2 OCPU y 12 GB en una tenancy Always Free; la página de precios de Oracle publica, en cambio, 3.000 OCPU-horas y 18.000 GB-horas. No resolver por suposición: verificar el límite efectivo en la consola/calculadora y en la cuenta elegida. También lista 200 GB combinados de volúmenes y cinco backups de volumen, Object Storage sujeto a tipo de cuenta, Vault con límites gratuitos, y Monitoring/Bastion incluidos. Límites publicados no prueban elegibilidad o capacidad de esta cuenta. [Always Free](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm), [lista de precios](https://www.oracle.com/latam/cloud/compute/cost-estimator/).

La región `sa-santiago-1` tiene un solo availability domain. Verificar que sea la región de inicio para poder usar Always Free; si no, no asumir que se puede cambiar. A1 no garantiza disponibilidad ni concurrencia. Confirmar home region, cuenta Free/Paid, cuota de forma, almacenamiento, backups y servicios disponibles en la consola antes de preparar un plan ejecutable. [Nota oficial de región Santiago](https://docs.oracle.com/en-us/iaas/releasenotes/changes/d1e38552-cf67-404d-9237-861c77b2e4f7/).

## Escenarios de costo de cómputo

Oracle publica A1 a USD 0,01 por vCPU-hora y memoria a USD 0,0015 por GB-hora; en ARM A1 1 OCPU equivale a 1 vCPU. Estimación simple con 730 horas/mes, antes de descuentos, impuestos o servicios adicionales:

| Escenario de cómputo | Cálculo indicativo | Importe mensual aproximado | Alcance |
|---|---:|---:|---|
| Always Free, si la cuenta califica y hay capacidad | dentro del límite efectivo confirmado en consola | USD 0 | No incluye costos o límites que excedan los beneficios; sujeto a elegibilidad y capacidad |
| A1 2 OCPU + 12 GB, 24/7, tarifa publicada | (2 × 0,01 + 12 × 0,0015) × 730 h | USD 27,74 | Solo cómputo estimado; tarifa y cuota deben reconfirmarse |
| A1 2 OCPU + 12 GB, 8 h × 20 días | (2 × 0,01 + 12 × 0,0015) × 160 h | USD 6,08 | Solo cómputo estimado para ventanas de prueba |

Excluir deliberadamente almacenamiento, copias, transferencia/IP, servicios extra, licencias e impuestos; confirmar valores en cost estimator. Se propone un tope provisional de **USD 40/mes total para staging**, no aprobado. Si una estimación real supera el tope, ajustar alcance o solicitar nueva aprobación antes de crear recursos. No incurrir gasto sin aprobación expresa del propietario y alertas/límites configurados cuando estén disponibles. [Estimador oficial A1](https://www.oracle.com/latam/cloud/compute/cost-estimator/).

## Límites de red y administración

- Abrir solo Java TCP 25565 y Bedrock UDP 19132 después de confirmar los puertos reales de configuración.
- SSH restringido por origen, red privada o Bastion; credenciales individuales, llaves rotables y acceso temporal. No abrir consola administrativa ni RCON públicamente.
- Base de datos privada, si fuera necesaria; limitar conexiones por componente. No incorporar una base de datos sólo para satisfacer una hipótesis del brief.
- Activar logs/métricas mínimas y revisar costos/retención; almacenar secretos en Vault o mecanismo nativo aprobado, no en Git.
- Staging no debe contener IP/UUID reales, datos reales de jugadores, logs de producción o copias de mundos productivos.

## Entrada a fase 4

1. Propietario aprueba tope de gasto, región y cualquier recurso pagado; responsable confirma home region, cuotas y capacidad disponibles.
2. Resolver o aceptar explícitamente identidad/vínculo, propietario de balance/recompensas, uso de datos/menores, retención y política de backups.
3. Seleccionar licencias y versiones exactas, guardar URLs/hash/configuración y validar origen de artefactos.
4. Aprobar matriz de red, roles IAM/sistema/juego, secretos, alertas y rollback.
5. Acordar muestra/dispositivos de cliente y plan para medir objetivo de 25 jugadores como evaluación beta, no promesa de capacidad OCI.

## Pruebas previstas en fase 4

- Aislamiento de red: endpoints esperados responden; RCON/SSH/BD quedan inaccesibles desde origen no autorizado.
- Pruebas de link válido, inválido, vencido, replay, revocación y autenticación Java/Bedrock.
- Recorrido Java 26.3 y Bedrock con la combinación exacta de Geyser/Floodgate/Paper; incluir ViaVersion solo si se decide admitir otras versiones Java. Registrar limitaciones.
- Recompensa y compra duplicadas, reintentos/desconexión y estado concurrente; comprobar consistencia de saldo/ítem.
- Backup/restauración sintéticos con integridad, revisión de secretos en logs y medición observada de RPO/RTO.
- Medición de TPS/MSPT, memoria, latencia, reinicios y concurrencia con 25 jugadores simulados o metodología acordada, declarando límites de la simulación.

Ninguna prueba o despliegue de esta lista se ha ejecutado en fase 3.
