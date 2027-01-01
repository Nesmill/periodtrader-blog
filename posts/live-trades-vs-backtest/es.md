Imagina que tu bot ganó 55% de sus operaciones en el backtest. Lo pones en vivo y gana 3 de las primeras 10. Dan ganas de apagarlo. Pero en este ejemplo hipotético, un bot que sigue funcionando empieza así de mal, o peor, cerca de una vez de cada diez.

Desde la versión 1.1.471, Period Trader dibuja las operaciones reales de un bot justo después del backtest del que salió, así que vas a ver esta comparación a menudo.[1] Aquí tienes cómo leerla sin engañarte, y algo que conviene revisar hoy si usas trailing stops.

## Qué te dicen 3 aciertos de 10

Piensa en dos bots hipotéticos. Cada ganancia y cada pérdida tienen el mismo tamaño, y una operación no afecta a la siguiente. Los costos no están incluidos.

- **El bot sigue funcionando:** gana 55% de las veces, como en el backtest. En promedio gana 0.10 por cada 1 que arriesga.
- **La ventaja desapareció:** ahora gana 45%. En promedio pierde 0.10 por cada 1 que arriesga.

El primer bot gana 3 o menos de 10 operaciones el 10.2% de las veces. Al segundo le pasa el 26.6% de las veces. Un mal comienzo hace más probable que tengas el segundo, pero a ambos les ocurre con suficiente frecuencia como para que diez operaciones no resuelvan la duda.

Con más operaciones se ve mejor, aunque despacio. La columna del medio muestra dónde cae un bot que funciona al menos 95% de las veces. La última muestra con qué frecuencia el bot sin ventaja cae en ese mismo rango y parece estar bien.

| Operaciones cerradas | Aciertos esperables del bot que funciona | El bot sin ventaja parece igual |
|---|---|---|
| 10 | 2 a 8 | 97% de las veces |
| 20 | 7 a 15 | 87% |
| 50 | 21 a 34 | 71% |
| 100 | 45 a 65 | 54% |
| 200 | 96 a 124 | 22% |
| 400 | 200 a 239 | 2% |

Son probabilidades binomiales exactas, y las operaciones reales son menos ordenadas: las ganancias y las pérdidas varían de tamaño, y las pérdidas suelen venir en grupo. Hicimos el cálculo con otra relación entre ganancia y pérdida en [cuántas operaciones necesitas para confiar en un backtest](/blog/how-many-trades-backtest?lang=es).

> Diez operaciones pueden mostrarte que algo va mal con tus órdenes. Casi nunca pueden mostrarte que algo va mal con tu estrategia.

## Lo normal es que en vivo vaya peor que en el backtest

Hay una segunda trampa. No elegiste un backtest al azar. Elegiste uno de los mejores, y parte de lo que lo hizo el mejor fue suerte.

Un estudio de 2016 comparó 888 estrategias creadas en la plataforma Quantopian con al menos seis meses de datos posteriores que sus autores no habían visto. El ratio de Sharpe del backtest, una medida común de rendimiento frente a riesgo, no decía casi nada de lo que vino después (R² por debajo de 0.025, donde 1 sería una predicción perfecta). Y cuantas más veces se había probado una estrategia, mayor era la diferencia.[2] Esos resultados posteriores también eran simulados, así que las órdenes reales podrían sumar más costos.[3]

Por eso, un resultado en vivo algo inferior al backtest es lo normal. La pregunta útil es si todavía alcanza para cubrir tus costos y tu riesgo.

## Cómo leer el nuevo gráfico

Lo encuentras en el panel de rendimiento de la investigación, en los **Detalles** del bot y en la página del propio backtest, una vez que un bot ha pasado a en vivo con él. Las dos partes comparten una imagen, pero sus cifras nunca se suman.[1][4]

- **Backtest, a la izquierda:** la misma curva simulada de siempre.
- **Sin probar:** si pasó más de un día entre el final del backtest y la puesta en marcha, ese tramo queda marcado. Nadie sabe qué habría hecho el bot ahí.
- **En vivo:** a partir de esta línea, cada escalón es una operación real ya cerrada, en otro color. Las operaciones en una cuenta demo llevan la etiqueta Demo.
- **Operación abierta:** aparece con una línea discontinua, como sin cerrar. Aún no cuenta en las cifras en vivo.

Debajo del gráfico, cada parte tiene su propia fila: crecimiento, peor caída, porcentaje de acierto, número de operaciones y período. Con menos de 20 operaciones cerradas, la app añade una nota: es pronto para comparar.[4] La tabla de arriba explica por qué tampoco conviene tomar la operación 20 como la meta.

### Tres formas en que la imagen puede engañarte

1. **Cada parte usa su propia escala de tiempo.** La parte en vivo siempre ocupa cerca de un tercio del ancho o más, aunque cubra una semana frente a un año de backtest. Una línea en vivo muy inclinada puede ser solo una línea estirada. Compara las cifras, no las pendientes.
2. **Una operación abierta en pérdida pasa desapercibida.** Ejemplo hipotético: empiezas con $1,000 y cierras tres operaciones con +$18. La fila en vivo dice +1.80%. Si hay una cuarta operación abierta que pierde $25, en realidad vas en −0.70%. Mira las dos cosas.
3. **El porcentaje se mide desde el capital inicial.** Es el que había al poner el bot en marcha, y un depósito posterior no cambia esa base. Si la app no tiene registro de ese capital, te avisa y no da porcentaje para esas operaciones.[4]

Además, los resultados en vivo de un bot se conservan cuando lo despliegas de nuevo. Antes, un nuevo despliegue los quitaba de la vista.[1]

## Antes de apagar el bot

Sigue este orden:

1. **Cuenta las operaciones cerradas.** Con menos de 20, busca fallos, no un veredicto.
2. **Compara los mismos días.** Vuelve a probar la estrategia con datos que incluyan el período en vivo. Si la nueva prueba también perdió en esos días, el mercado fue difícil para esta estrategia. Si ganó mientras tú perdías, revisa tus ejecuciones, el spread, las comisiones y las operaciones que faltaron.
3. **Compara el tamaño de las ganancias y las pérdidas,** no solo el porcentaje de acierto. Un bot puede acertar menos y seguir bien si sus ganancias son más grandes.
4. **Usa un límite de pérdida fijado de antemano.** No necesitas probar que un bot está roto para detenerlo. Si llega a lo máximo que aceptaste perder, detenlo, aunque sea en la operación 12. Comparamos varias reglas en [si tu estrategia está rota o solo en drawdown](/blog/strategy-broken-or-drawdown?lang=es).

## Revisa hoy tus trailing stops

Si pusiste un trailing stop por tu cuenta antes de la versión 1.1.472, abre la operación y confirma que siga activo. Cuando un exchange se desconectaba por un momento, por ejemplo mientras la app se abría o mientras cambiabas una clave, la app podía quitar el trailing stop. La operación y su último stop loss seguían en su sitio, pero el stop ya no seguía el precio.[5]

Ahora espera y continúa cuando el exchange vuelve. Quedan dos límites: tu trailing stop solo se mueve mientras Period Trader está abierto, y termina si el precio de entrada de la operación cambió durante la desconexión, por ejemplo porque la ampliaste.[4]

## Otros cambios desde el 25 de diciembre

- **Cerrar de nuevo si no hay respuesta:** si un exchange no responde a un cierre, la app vuelve a leer tu cuenta. Si la operación sigue abierta, puedes intentarlo otra vez tras unos 10 segundos. Antes tenías que esperar 15 minutos.[1]
- **Los stops movidos se quedan en su sitio:** en PeriodTrader Exchange y en otras cuentas que no son la predeterminada, el stop o el objetivo que mueves ya no vuelve atrás en el gráfico.[6]
- **El aviso del mínimo de $10 cambió de lugar:** en el artículo del 25 de diciembre te dijimos que lo buscaras en la tarjeta del bot. Ahora aparece una vez, al iniciar un nuevo bot de investigación para PeriodTrader Exchange. Las pruebas en vivo siguen operando ese mínimo cuando su riesgo pide menos, así que [el cálculo](/blog/minimum-order-real-risk?lang=es) sigue siendo válido.[7]
- **Brókers asociados:** Exness, ThinkMarkets, Eightcap, Dominion Markets y Axi aparecen ahora en el panel de MetaTrader 5. Una cuenta conectada allí puede activar bots de investigación adicionales en el plan Free y, si es real, créditos de IA mensuales. Podemos recibir una comisión si abres una cuenta con esos enlaces, así que compara por tu cuenta los costos y la regulación.[8][9]
- **Inicio de sesión en MetaTrader 5:** ahora se confirma solo. En Ajustes también ves los navegadores conectados a tu PC, con un interruptor que desactiva el acceso desde el teléfono y la web.[9]
- **Conexiones:** el exchange que conectas o desconectas actualiza la barra superior al momento, y los mensajes de los bots nombran bien a PeriodTrader Exchange.[10][11]
- **Historiales de investigación largos:** las páginas de investigación ya no se bloquean, y la app vuelve a abrirse en los PC donde podía detenerse al iniciar.[8][12]

## Fuentes

- [1] [Period Trader v1.1.471](https://github.com/Nesmill/period-trader/releases/tag/v1.1.471)
- [2] Wiecki, Campbell, Lent y Stauth (2016), [resumen en Quantpedia](https://quantpedia.com/quantopians-academic-paper-about-in-vs-out-of-sample-performance-of-trading-alg/), en inglés
- [3] [Resumen del mismo estudio en CXO Advisory](https://www.cxoadvisory.com/big-ideas/in-sample-vs-out-of-sample-performance-of-888-trading-strategies/), en inglés
- [4] Reglas del gráfico, notas y límites leídos directamente en la app, versión 1.1.472.
- [5] [Period Trader v1.1.472](https://github.com/Nesmill/period-trader/releases/tag/v1.1.472)
- [6] [Period Trader v1.1.468](https://github.com/Nesmill/period-trader/releases/tag/v1.1.468)
- [7] [Period Trader v1.1.463](https://github.com/Nesmill/period-trader/releases/tag/v1.1.463)
- [8] [Period Trader v1.1.466](https://github.com/Nesmill/period-trader/releases/tag/v1.1.466)
- [9] [Period Trader v1.1.467](https://github.com/Nesmill/period-trader/releases/tag/v1.1.467)
- [10] [Period Trader v1.1.469](https://github.com/Nesmill/period-trader/releases/tag/v1.1.469)
- [11] [Period Trader v1.1.470](https://github.com/Nesmill/period-trader/releases/tag/v1.1.470)
- [12] [Period Trader v1.1.464](https://github.com/Nesmill/period-trader/releases/tag/v1.1.464)
