¿Está listo para operar en vivo tu mejor backtest en la nube? En Period Trader, guardar un resultado no es lo mismo que autorizar órdenes reales.[1][3] La actualización de Windows te deja ver qué falta entre un paso y el otro: en la tarjeta de un resultado apto puedes abrir la revisión del despliegue.[1]

## Por qué un ganador puede quedarse en investigación

Puedes iniciar una investigación en la nube desde el panel sin colocar una orden real. La búsqueda puede seguir aunque apagues la PC, pero eso no convierte la investigación en un bot que opera. Una configuración que sale bien parada en las pruebas todavía puede fallar en los controles para operar en vivo. En ese caso, Period Trader puede guardar el resultado y seguir probando, sin tratar ese resultado guardado como permiso para operar. El capital simulado no sirve para financiar un despliegue en vivo.[1][3]

La diferencia importa si eliges parar al encontrar el primer ganador. Ahora, si la configuración no pasa los controles para operar en vivo, la investigación en la nube sigue probando. Si una búsqueda anterior se detuvo con un resultado que nunca se verificó para operar, puedes reanudarla sin empezar de cero. La tarjeta también puede indicar cuándo un bot sí está operando en la nube. No es el mismo estado que tener un resultado para revisar.[1][2]

## Qué ves antes de autorizar operaciones

A partir de la v1.1.455 en Windows, abre la tarjeta de investigación en la nube de un resultado apto y elige **Revisar despliegue en la nube**. Verifica tu cuenta en el navegador y vuelve a la revisión. Iniciar sesión no activa el bot: puedes leer la propuesta sin habilitar operaciones reales.[1]

La revisión muestra el riesgo objetivo y el límite de tamaño de la posición, junto con las reglas del stop y del objetivo. Distingue las salidas fijas de las salidas con seguimiento compatibles, para que compruebes si el nivel se queda fijo o se mueve según la estrategia guardada. El riesgo objetivo no es un tope de pérdida: la revisión advierte que el stop puede sufrir deslizamiento. Solo se habilitan las operaciones si confirmas por separado. Si lo único que quieres es ver qué reglas usaría esa configuración, puedes quedarte en la revisión.[1]

## Qué queda abierto cuando detienes nuevas entradas

Si un bot en la nube ya está habilitado, Windows ofrece una acción distinta: **Detener entradas en la nube**. Detiene las entradas nuevas y las actualizaciones de seguimiento, pero no cierra una posición existente ni cancela las protecciones ya colocadas. Frenar las entradas y cerrar una posición son acciones distintas. Después de detenerlas, comprueba si aún hay una posición abierta en vez de darla por cerrada.[1]

## Otros cambios que puedes ver desde el panel

- **Notificaciones y Ayuda:** Notificaciones guarda el historial de alertas, operaciones, investigaciones y despliegues. Puedes ocultar un aviso o despejar la bandeja y recuperar los elementos desde **Ocultas**. Ocultar el aviso no desactiva la alerta de precio: las alertas se gestionan desde la campana del gráfico. En **Ayuda** puedes reportar un problema, adjuntar una captura o grabación y seguir su estado en **Mis reportes**.[2][3]
- **Recorridos y diario:** Hay clips cortos en inglés y español en los nueve recorridos. Abre **Recorrido** para verlos. Puedes ampliar el reproductor sin perder el paso, y las instrucciones escritas siguen disponibles sin conexión. El menú **Más filtros** del diario se mantiene abierto al actualizarse la vista.[2]
- **Cuentas entre pantallas:** Arrastra los nombres de las cuentas para reordenar el panel. Los dibujos acompañan al instrumento entre temporalidades y teléfonos vinculados. Si tienes la misma cuenta de Bybit o cartera de Hyperliquid conectada en Windows y en tu teléfono, aparece una sola vez en la app móvil desde la versión 1.8.5. Para operar manualmente desde el teléfono sigue haciendo falta la conexión del propio teléfono.[3][5]

## Un dato que falta no equivale a cero

La cuenta de PeriodTrader Exchange ahora muestra el saldo de trading y el total. Si no se puede leer el saldo, aparece un guion en vez de un cero incorrecto.[7] Durante la investigación, los mensajes distinguen entre una conexión no disponible y una solicitud rechazada.[6][8] Si el exchange no responde por un momento al consultar las reglas de un mercado, la investigación espera dos segundos y repite esa consulta una vez. Si el exchange rechaza la solicitud, no la repite. Lo que se reintenta es una lectura de datos, no una operación.[4]

También cambian dos detalles en los reportes de error: la limpieza ya no registra un fallo si la carpeta de un backtest antiguo ya no existe, y si detienes la app fuera del cierre normal, los mensajes de los procesos de investigación ya no aparecen como errores de la app. Además, los gráficos de investigación usan el historial de la cuenta correcta y el mapa de calor no muestra un resumen en vivo si faltan cotizaciones.[3][4][8]

## Fuentes

- [1] [Period Trader v1.1.455](https://github.com/Nesmill/period-trader/releases/tag/v1.1.455)
- [2] [Period Trader v1.1.454](https://github.com/Nesmill/period-trader/releases/tag/v1.1.454)
- [3] [Period Trader v1.1.453](https://github.com/Nesmill/period-trader/releases/tag/v1.1.453)
- [4] [Period Trader v1.1.452](https://github.com/Nesmill/period-trader/releases/tag/v1.1.452)
- [5] [Period Trader v1.1.451](https://github.com/Nesmill/period-trader/releases/tag/v1.1.451)
- [6] [Period Trader v1.1.450](https://github.com/Nesmill/period-trader/releases/tag/v1.1.450)
- [7] [Period Trader v1.1.449](https://github.com/Nesmill/period-trader/releases/tag/v1.1.449)
- [8] [Period Trader v1.1.448](https://github.com/Nesmill/period-trader/releases/tag/v1.1.448)
