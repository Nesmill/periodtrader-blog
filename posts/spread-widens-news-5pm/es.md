El 10 de diciembre de 2026 salió el dato de inflación de Estados Unidos y el spread del EUR/USD pasó de 0.5 a 3.4 pips. Es el momento del que siempre te advierten. Pero el spread más ancho de ese día llegó casi nueve horas después, sin ningún dato en pantalla: 5.5 pips, a las 5:15 p.m. de Nueva York.

Medimos esos dos momentos, y varios más, en el archivo público de ticks de un bróker, Exness.[1] Los números del tuyo serán distintos. Vale la pena revisar el patrón en tu propia cuenta, porque un spread ancho puede cerrarte una operación a un precio que tu gráfico nunca muestra.

## Dos precios, un solo gráfico

Cada par tiene dos precios. Compras al ask y vendes al bid, y el spread es la distancia entre los dos. En un lote estándar de EUR/USD, un pip vale $10: 0.5 pips cuestan $5 y 5.5 pips cuestan $55.

MetaTrader 5 construye sus velas con el bid.[2] El ask no aparece si no lo activas. Eso importa para los stops:

- **Una compra** se cierra vendiendo, así que su stop se revisa con el bid, el precio que ves.
- **Una venta** se cierra comprando, así que su stop se revisa con el ask, el precio que no ves.[3]

Cuando el spread se abre, el ask puede subir aunque la vela casi no se mueva.

## Qué hizo el spread en seis datos de Estados Unidos

Todas las horas son de Nueva York. "Normal" es la mediana del spread en la hora anterior al dato. "Pico" es la cotización más ancha desde diez minutos antes hasta diez minutos después. "Tiempo abierto" suma los segundos en que el spread superó una vez y media lo normal dentro de esa ventana.

| Fecha y dato | Normal | Pico | Tiempo abierto | Máximo, 4 a 6 p.m. |
| --- | --- | --- | --- | --- |
| 6 nov, empleo | 0.6 | 1.4 | 164 s | 1.4 |
| 10 nov, inflación | 0.6 | 3.4 | 163 s | 5.7 |
| 18 nov, minutas de la Fed | 0.6 | 0.6 | 0 s | 3.2 |
| 4 dic, empleo | 0.5 | 1.4 | 138 s | 3.4 |
| 9 dic, decisión de la Fed | 0.5 | 1.4 | 152 s | 6.9 |
| 10 dic, inflación | 0.5 | 3.4 | 108 s | 5.5 |

*Spread del EUR/USD en pips, archivo de ticks de Exness. El 6 de noviembre y el 4 de diciembre fueron viernes, cuando el mercado cierra por el fin de semana a las 5 p.m.*

Hay tres cosas que llaman la atención.

**Empieza antes del dato.** En los cinco casos en que el spread se movió, ya había subido a 1.4 pips cerca de un minuto y medio antes. El pico de 3.4 pips de los dos días de inflación duró menos de un segundo.

**No pasa con todos los datos.** Las minutas de la Fed de noviembre no movieron el spread. Las de la reunión de diciembre salen hoy, 30 de diciembre, a las 2 p.m.[4] Que una publicación haya sido tranquila no asegura nada sobre la próxima.

**El final del día en Nueva York fue peor.** Revisamos 34 sesiones, de lunes a jueves, entre el 2 de noviembre y el 29 de diciembre. En las 34, el spread más ancho del EUR/USD entre la medianoche y las 6 p.m. llegó después de las 4 p.m. En 32 de ellas llegó entre las 5 y las 6 p.m.

El USD/JPY fue más extremo. El 10 de diciembre su spread tuvo un pico de 1.2 pips con la inflación y de 34.9 pips a las 5:21 p.m.

Un análisis de FXStreet publicado el 28 de diciembre encontró la misma hora. Usó el historial del mismo bróker durante 65 tardes y obtuvo una mediana de 2.6 pips en EUR/USD de 5 a 6 p.m., contra 0.6 en la mañana de Nueva York. Una segunda fuente de precios también mostró un spread más ancho en esa hora.[5]

## Por qué se abre

Alguien tiene que cotizar los dos precios, y ese alguien puede perder dinero cuando el precio está a punto de saltar. Un estudio clásico sobre los bonos del Tesoro de Estados Unidos, de Michael Fleming y Eli Remolona, encontró que el spread se abre de forma drástica en el momento del anuncio, y lo relacionó con la preocupación de los intermediarios por el inventario que tienen en sus manos.[6] Un informe del BIS sobre el mercado de divisas describe la misma defensa: los intermediarios abren sus precios cuando la volatilidad aumenta su riesgo.[7]

Lo del final del día tiene que ver con la hora. Las cinco de la tarde en Nueva York es el rollover diario: termina un día de operación en divisas y empieza el siguiente. Podemos medir que el spread se abre a esa hora. Nuestros datos no prueban la causa.

## El stop que tu gráfico nunca tocó

Esta es una operación hipotética sobre cotizaciones reales del 10 de noviembre. Elegimos el nivel del stop para mostrar el efecto.

1. Justo antes de la inflación vendes EUR/USD a 1.12120, con el stop en 1.12240. Son 12 pips de riesgo, con un tamaño calculado para perder $100.
2. Un segundo y medio después de las 8:30, el bid llega a 1.12225. Ese es el máximo que mostrará tu vela, 1.5 pips por debajo de tu stop.
3. En ese mismo instante el spread es de 3.4 pips, así que el ask está en 1.12259. Tu stop se activa.
4. Si se ejecuta a ese ask, pierdes 13.9 pips, unos $116.
5. En ese mismo minuto, el ask baja a 1.11800, que son 32 pips a tu favor.

Con el spread normal de 0.6 pips, el ask habría estado en 1.12231 y el stop habría sobrevivido.

> El gráfico dice que el precio nunca llegó. El gráfico te está mostrando el otro precio.

## El spread no fue el mayor problema

El 10 de diciembre, una cotización tenía el ask en 1.08628. La siguiente, 0.12 segundos después, lo tenía en 1.08804. Es un salto de 17.6 pips, y solo 2 vinieron del spread más ancho. El resto fue el propio precio moviéndose.

Una venta hipotética con el stop en 1.08640 no tenía ninguna cotización para cerrar cerca de ese nivel. La primera disponible era 16.4 pips peor. Un spread más estrecho casi no habría ayudado. Hablamos de ese problema en [qué le hace un salto de precio a tu stop](/blog/stop-loss-holiday-gap?lang=es).

Así que cada momento trae un riesgo distinto. Con un dato, el mayor peligro es el salto. Al final del día en Nueva York, el spread puede hacer el daño por sí solo.

## Qué le hace esto a un backtest

La mayoría de los backtests cobra un mismo spread en todas las operaciones. En nuestros datos de diciembre, ponderados por tiempo de lunes a viernes, el promedio del EUR/USD fue de 0.61 pips, y el spread superó 1 pip solo el 4.4% del tiempo. Como promedio, 0.61 es correcto. Para una estrategia que opera después de las 5 p.m., está muy lejos de la realidad.

| Distancia del stop | Costo con el promedio de 0.61 | Costo con 3.0, la mediana de 5 a 6 p.m. |
| --- | --- | --- |
| 5 pips | 0.12R | 0.60R |
| 10 pips | 0.06R | 0.30R |
| 30 pips | 0.02R | 0.10R |

*Costo hipotético de un spread completo por operación, donde R es la cantidad que arriesgas. La mediana de 3.0 cubre de lunes a jueves, del 1 al 29 de diciembre.*

Una estrategia que gana 0.15R por operación antes de costos sobreviviría a la primera columna con un stop de 10 pips y perdería dinero en la segunda. En nuestro artículo sobre [costos de trading](/blog/trading-costs-spread-commission-slippage?lang=es) explicamos cómo trabajar con R.

Period Trader también tiene este límite. Cuando MetaTrader 5 puede entregar las cotizaciones, sus backtests cobran un spread promedio de las últimas 72 horas de tu cuenta. Es mejor que una sola lectura, pero sigue siendo un único número para todas las horas del día.

## Cinco revisiones para tus operaciones

1. **Activa la línea Ask.** En MetaTrader 5 está en las propiedades del gráfico, en la opción para mostrar la línea del precio Ask.
2. **Deja espacio por encima del stop de una venta.** Suma a la distancia el spread más ancho que esperas y luego reduce la posición para que el riesgo en dólares sea el mismo.
3. **Mira el reloj.** Averigua qué hora es donde vives cuando en Nueva York son las 5 p.m. En República Dominicana son las 6 p.m. en invierno y las 5 p.m. en verano.
4. **Mira el calendario.** El próximo informe de empleo de Estados Unidos sale el 8 de enero y el de inflación el 13 de enero, ambos a las 8:30 a.m.[8] En el gráfico de Period Trader, el botón **Noticias** abre el calendario económico.
5. **Separa tu backtest por hora.** Si la ganancia viene de operaciones abiertas o cerradas entre las 5 y las 6 p.m., repite la prueba con el spread de esa hora.

Para medir tu propio bróker, abre Símbolos en MetaTrader 5, pide los ticks de un par y expórtalos.[9] Resta el bid del ask y busca el máximo de cada hora. Esa tabla te dirá más sobre tus stops que el spread que anuncia la web del bróker.

## Fuentes

- [1] [Exness: archivo público de ticks](https://ticks.ex2archive.com/), EUR/USD y USD/JPY, del 2 de noviembre al 29 de diciembre de 2026; cálculos propios
- Ayuda de MetaTrader 5: [2] [ajustes del gráfico](https://www.metatrader5.com/en/terminal/help/charts_advanced/charts_settings), [3] [cómo se revisan los stops](https://www.metatrader5.com/en/terminal/help/trading/general_concept), [9] [historial de ticks](https://www.metatrader5.com/en/terminal/help/trading/market_watch)
- [4] [Reserva Federal: calendario de diciembre de 2026](https://www.federalreserve.gov/newsevents/2026-december.htm)
- [5] [FXStreet: el spread a las 5 p.m. de Nueva York](https://www.fxstreet.com/analysis/eur-usd-and-usd-jpy-spreads-are-about-four-times-wider-at-5-pm-et-year-end-is-usually-no-worse-202612281253)
- [6] [Fleming y Remolona, Journal of Finance, 1999](https://doi.org/10.1111/0022-1082.00172)
- [7] [BIS Papers n.º 90: liquidez en el mercado de divisas de América](https://www.bis.org/publications/paper-90-foreign-exchange-liquidity-americas.pdf)
- [8] Oficina de Estadísticas Laborales de Estados Unidos: [fechas del informe de empleo](https://www.bls.gov/schedule/news_release/empsit.htm), [fechas de la inflación](https://www.bls.gov/schedule/news_release/cpi.htm)
