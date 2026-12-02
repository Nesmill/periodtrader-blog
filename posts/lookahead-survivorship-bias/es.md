Algunos backtests no tienen mala suerte ni están sobreajustados. Simplemente están mal: en algún punto del código o de los datos, la estrategia ve algo que no podía saber en ese momento, o las perdedoras desaparecieron del test sin que nadie lo notara. El resultado parece una ventaja, y se esfuma el día en que la estrategia opera en vivo.

Este artículo cubre los dos culpables más comunes, el sesgo de anticipación (look-ahead) y el sesgo de supervivencia, con dos simulaciones hipotéticas que muestran cuánto pueden inflar un resultado y una lista de comprobación para detectar ambos. Todas las cifras salen de simulaciones, no de trading real, salvo donde se cita una fuente.

## Sesgo de anticipación: operar con información del futuro

El sesgo de anticipación ocurre cuando un backtest usa datos que no estaban disponibles en el momento de la decisión. En el trading en vivo no puede pasar, porque el futuro todavía no existe. En un backtest todas las velas ya están en el disco, así que basta un índice equivocado para que el futuro se cuele.

Los sospechosos habituales son detalles pequeños:

- **Ejecuciones en la misma vela.** La señal se calcula con el cierre de una vela, pero la operación se ejecuta en la apertura de esa misma vela, un precio que llegó horas o minutos antes de que la señal existiera.
- **Velas de marco temporal mayor sin terminar.** Una estrategia horaria filtra sus operaciones con "el cierre diario de hoy", que solo se conoce al final del día.
- **Indicadores que usan velas posteriores.** Los pivotes, los fractales y el zigzag solo se confirman unas velas después. Si el backtest los coloca en la vela donde aparecen en el gráfico, conoce el giro por adelantado.
- **Datos revisados o ajustados.** Los precios y datos corregidos después del hecho no son lo que un trader veía en ese momento.

El manual de Pine Script de TradingView llama a la versión visible de este problema repainting, que define como el comportamiento de un script que hace que los cálculos o gráficos históricos y en tiempo real se comporten de forma distinta. Estima que "más del 95%" de los indicadores existentes muestra alguna forma de repainting, casi siempre inofensiva, pero califica de inaceptables los scripts que filtran información del futuro hacia el pasado. Su ejemplo es una consulta a un marco temporal mayor con el look-ahead activado, que en las velas históricas devuelve datos del futuro, algo que el manual califica de "peligrosamente engañoso", mientras que en tiempo real no hay forma de anticiparse.

### Una simulación hipotética: una vela de trampa

> **Simulación hipotética.** 200 trayectorias de precio aleatorias de 18,000 velas horarias cada una, construidas como un paseo aleatorio sin tendencia, así que ninguna estrategia puede tener una ventaja real. La regla: entrar en largo cuando el cierre cruza por encima de su media de 20 velas y salir al cierre cinco velas después. Sin costos. Probamos tres versiones de la misma regla.

| Versión | Operaciones | Win rate | Promedio por operación | Profit factor | Backtests de 100 operaciones en ganancia |
|---|---|---|---|---|---|
| Correcta: señal al cierre, entrada en la apertura de la vela siguiente | 171,942 | 49.9% | 0.00% | 1.00 | 49.9% |
| Fuga 1: entrada en la apertura de la vela de la señal | 171,864 | 70.1% | +0.25% | 3.80 | 100% |
| Fuga 2: entrada correcta, pero filtrada con el cierre diario del mismo día | 95,624 | 66.0% | +0.17% | 2.86 | 100% |

La versión correcta hace exactamente lo que debe sobre datos aleatorios: gana más o menos la mitad de sus operaciones y el profit factor es 1.00. Adelantar la entrada una sola vela convierte la misma regla en algo que gana el 70% de las veces con un profit factor de 3.80. Cada uno de los backtests de 100 operaciones construidos con ella terminó en ganancia.

Además, las fugas parecen realistas. Ninguna versión ganó todas sus operaciones, y en sus primeras 500 operaciones la fuga 1 aún tuvo un drawdown del 3.1% y la fuga 2 uno del 1.5%. Nada en la curva de capital dice "imposible". Eso es lo que hace peligroso al sesgo de anticipación: una fuga pequeña produce un resultado que parece una estrategia muy buena, no un error.

## Sesgo de supervivencia: probar solo con las ganadoras

El sesgo de supervivencia ocurre cuando el test usa solo los mercados que existen hoy. Las acciones que quebraron o salieron de bolsa, los fondos que cerraron y las monedas que un exchange retiró no están en la lista de hoy, y casi siempre desaparecieron porque les fue mal.

La investigación sobre esto es antigua y consistente. Elton, Gruber y Blake siguieron todos los fondos mutuos que existían a finales de 1976 y señalan que los fondos que desaparecen suelen hacerlo por un mal rendimiento. Shumway encontró un problema relacionado en la base de datos de acciones CRSP que usan los académicos: la mayoría de las acciones excluidas de bolsa por mal rendimiento no tenía ningún retorno de exclusión, y los retornos omitidos promedian alrededor de −30%. Propuso probar las estrategias con −30% en lugar de los retornos que faltan, y con −100% como límite superior.

### Una simulación hipotética: un universo sin ventaja

> **Simulación hipotética.** 1,000 acciones durante 10 años de retornos mensuales. Cada acción tiene un retorno mensual esperado de exactamente cero y una volatilidad mensual del 12%. Una acción sale de bolsa el primer mes en que su precio cae por debajo del 10% de su valor inicial, y el retorno de ese mes se sustituye por −30% o −100%, los dos valores que propone Shumway. Repetimos el experimento completo en 200 universos. La estrategia: cada mes, comprar el 10% de las acciones que más cayeron el mes anterior y mantenerlas un mes.

| Retorno de exclusión | Acciones excluidas en 10 años | Comprar y mantener, todas, por año | Comprar y mantener, solo supervivientes, por año | Estrategia, todas, por año | Estrategia, solo supervivientes, por año |
|---|---|---|---|---|---|
| −30% | 20.0% | −0.14% | +1.97% | −0.86% | +5.66% |
| −100% | 19.6% | −0.14% | +2.04% | −4.18% | +5.67% |

Las cifras son medianas de los 200 universos. Un backtest con las supervivientes, que es lo que obtienes si descargas la lista de acciones de hoy y pruebas los últimos diez años, muestra que una estrategia de "comprar a las perdedoras" gana alrededor del 5.7% al año. En el universo completo, la misma estrategia pierde dinero. En los 200 universos, el backtest con solo supervivientes superó al completo.

La razón es sencilla: comprar a las que más cayeron el mes pasado es apostar a que se recuperen. En los datos con solo supervivientes, cada acción es una que sí se recuperó, al menos lo suficiente para seguir cotizando. Las que siguieron cayendo se eliminaron antes de que empezara el backtest.

La misma lógica se aplica fuera de las acciones. Un backtest de cripto construido con las monedas que un exchange lista hoy deja fuera cada moneda que ha retirado desde entonces. Una estrategia que rota hacia "los fondos más fuertes" o "las 20 principales monedas" necesita la lista tal como era en cada fecha, no como es ahora.

## Cómo detectar ambos antes de que cuesten dinero

Ninguno de los dos sesgos aparece en la curva de capital. Tienes que revisar el método:

- **Anota cuándo se conoce cada valor.** Para cada dato de entrada, apunta el momento exacto en que existe. Una señal que sale del cierre de una vela solo puede operar en la vela siguiente.
- **Repite el test con la entrada una vela más tarde.** Si los resultados se desploman, la estrategia vivía del momento de sus ejecuciones, lo cual es una señal de alerta incluso cuando no hay una fuga clara.
- **Compara el backtest con las señales en tiempo real.** Ejecuta la estrategia hacia adelante con datos en vivo y sin órdenes, y luego repite el backtest sobre los mismos días. Las operaciones deberían coincidir. Si el backtest muestra señales que nunca aparecieron en tiempo real, algo hace repainting.
- **Usa solo valores confirmados del marco temporal mayor.** En un gráfico horario, la tendencia diaria debe salir de la vela diaria de ayer, no de la de hoy.
- **Revisa de dónde sale tu lista de mercados.** Para acciones, usa una base de datos que incluya las empresas excluidas de bolsa y sus retornos de exclusión. Para cripto y fondos, usa la lista tal como era en cada fecha.
- **Desconfía de los resultados demasiado suaves.** Un win rate muy alto, un drawdown muy pequeño o un profit factor muy alto son con más frecuencia un error que una ventaja.

Algunas de estas comprobaciones se pueden automatizar, pero solo en los casos evidentes. En Period Trader, **Ajustes → Despliegue** tiene una sección **No ajustable** con reglas fijas para los backtests que son artefactos y no simplemente débiles: un retorno por encima del 500% se rechaza como artefacto de anticipación, se rechazan un profit factor de cientos con 100 operaciones o más y un drawdown de cero con 100 operaciones o más, y la validación walk-forward tiene que aprobarse. Fíjate en lo que eso significa para la simulación de arriba: la fuga 1, con su profit factor de 3.80 y sus drawdowns reales, no activaría ninguno de esos límites. Reglas como estas detectan resultados imposibles; las fugas sutiles siguen necesitando las comprobaciones de la lista.

> Un backtest solo puede ser tan honesto como sus datos y su reloj. Si la estrategia no podía saberlo en ese momento, o no podía operarlo en ese momento, no debe estar en el test.

## Lecturas recomendadas

- TradingView, manual de Pine Script, [Repainting](https://www.tradingview.com/pine-script-docs/concepts/repainting/) (en inglés).
- Shumway (1997), [The Delisting Bias in CRSP Data](https://doi.org/10.1111/j.1540-6261.1997.tb03818.x), *The Journal of Finance* 52(1). Hay una copia del autor en [tylergshumway.org](https://www.tylergshumway.org/Shumway-DelistingBiasCRSP-1997.pdf).
- Elton, Gruber y Blake (1996), [Survivorship Bias and Mutual Fund Performance](https://doi.org/10.1093/rfs/9.4.1097), *The Review of Financial Studies* 9(4).
