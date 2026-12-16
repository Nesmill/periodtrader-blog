Una misma vela puede dejar una operación hipotética en +2R o en −1R sin que cambie un solo precio del gráfico. Si el stop y el objetivo quedan dentro del rango de la vela, el resultado depende de cuál nivel tocó primero el precio. Eso no se ve en la vela.

## Una vela, dos operaciones posibles

Imagina una posición larga hipotética que ya está abierta desde 100 cuando comienza la vela. El stop está en 98 y el objetivo está en 104. Las dos órdenes de salida están activas antes de la apertura. La primera que se ejecuta cierra la posición completa y cancela la otra. Solo para este ejemplo, supón que el precio pasa por cada nivel sin saltos, que las órdenes se ejecutan al precio indicado y que no hay comisiones ni slippage.

La vela abre en 100, marca un máximo de 105 y un mínimo de 97, y cierra en 101. Los cuatro valores son la apertura, el máximo, el mínimo y el cierre, o sea, el OHLC. Estos dos recorridos encajan con la misma vela. Las flechas muestran caminos posibles, no operaciones observadas.

| Recorrido hipotético | Primera salida | Resultado hipotético |
| --- | --- | --- |
| 100 → 105 → 97 → 101 | Objetivo en 104 | +2R |
| 100 → 97 → 105 → 101 | Stop en 98 | −1R |

Aquí, 1R es la distancia de dos puntos entre la entrada y el stop. El objetivo queda cuatro puntos por encima de la entrada: en el primer recorrido, la salida hipotética da +2R. En el segundo, la salida queda dos puntos por debajo de la entrada: −1R. El máximo y el mínimo indican que ambos recorridos cruzan los dos niveles. Que la vela haya cerrado por encima de la entrada no dice cuál salida se activó primero.

## Averigua qué regla usó el simulador

Si una plataforma muestra una sola salida para esa vela, tuvo que resolver la secuencia con algo más que esos cuatro precios. En la simulación histórica predeterminada de TradingView, el emulador de bróker elige un recorrido supuesto según qué tan cerca esté la apertura del máximo o del mínimo.[1] El modo estándar de NinjaTrader también usa esa cercanía para dividir la vela en tres tramos virtuales.[2] Son reglas documentadas de simulación, no observaciones de lo que pasó en el mercado.

Busca la regla de ejecución del motor y de la configuración que generaron tu reporte. La marca de salida muestra lo que registró el simulador, no qué órdenes habría ejecutado el mercado. Revisa también desde cuándo estaban activas las órdenes. En el ejemplo, la posición ya estaba abierta. Si la entrada ocurrió dentro de la vela, uno de los extremos pudo darse antes de que se activaran las salidas. Un toque anterior no cuenta para una orden que aún no existía.

## Mide cuánto pesa ese supuesto

Empieza con una lista de operaciones en las que ambas salidas ya estaban activas y el rango abarca los dos niveles. Separa esos casos de las operaciones cuya secuencia sí conoces. Compara dos escenarios para esa lista: primero, que cada caso ambiguo salió por el objetivo; después, que cada uno salió por el stop. En esta primera comparación, deja intacto el resto del registro.

Supón que un registro hipotético contiene cuatro operaciones ambiguas como la del ejemplo y que las demás suman −6R. Si priorizas el objetivo, a los −6R se les suman cuatro resultados de +2R: el total queda en +2R. Si priorizas el stop, a los −6R se les suman cuatro resultados de −1R: el total queda en −10R. Hay 12R de diferencia y un cambio de signo sin modificar la señal de entrada. Ninguno de los dos escenarios estima con qué frecuencia se tocó primero el stop o el objetivo. La comparación mide sensibilidad al supuesto; no es un pronóstico ni establece un límite de pérdidas en vivo.

Si una salida cambia la próxima entrada, el tamaño de la posición o la posibilidad de aceptar otra señal, también puede cambiar las operaciones posteriores. En ese caso, el segundo paso es repetir el backtest completo con cada regla de ejecución disponible, sin dar por hecho que se mantendrá el mismo registro.

## Revisa la secuencia sin cambiar la señal

Si tienes datos más detallados, úsalos para revisar la ejecución y deja la señal en su temporalidad original. TradingView documenta el uso de velas de menor temporalidad para obtener más detalle histórico cuando están disponibles. NinjaTrader describe el uso de una serie secundaria más granular para simular las ejecuciones.[1][2] Si cada nivel se toca en una vela más pequeña distinta y las dos órdenes estaban activas, puedes determinar cuál nivel se alcanzó primero en la serie de precios registrada. Si ambos toques caen en una misma vela pequeña, queda la misma duda. Conocer mejor la secuencia de precios no demuestra que tu orden se habría ejecutado.

Para encontrar un caso que valga la pena revisar en Period Trader, abre los detalles de un backtest y elige **Ver en el gráfico** para ver las operaciones registradas. Empieza por una vela que abarque los dos niveles de salida. Anota los precios, desde cuándo estaban activas las órdenes y qué salida registró el backtest. Si los datos más detallados no te permiten resolver la secuencia, marca ese caso como ambiguo y conserva los dos escenarios al comparar resultados. La forma de la vela no te dice en qué orden se negociaron los precios.

## Fuentes

- [1] [TradingView: Pine Script Strategies](https://www.tradingview.com/pine-script-docs/concepts/strategies)
- [2] [NinjaTrader: Understanding Historical Fill Processing](https://static.ninjatrader.com/support/helpGuides/nt8/understanding_historical_fill_.htm)
