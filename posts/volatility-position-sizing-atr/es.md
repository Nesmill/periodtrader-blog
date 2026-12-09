Un lote de oro en un martes tranquilo y un lote de oro el día de una sorpresa de un banco central son la misma orden, pero no son la misma apuesta. Los mercados no se mueven a velocidad constante, así que un tamaño de posición que ignora la volatilidad cambia tu riesgo en silencio de una operación a otra. En este artículo vemos cómo funciona el tamaño ajustado por volatilidad, qué tiene que ver el Average True Range (ATR) y qué puede y qué no puede resolver, con una simulación que puedes comprobar.

## La volatilidad llega en rachas

Si el precio se moviera lo mismo cada día, un lote fijo y un stop fijo en pips bastarían. No es así. Uno de los hechos mejor documentados de los mercados es que la volatilidad se agrupa: a los días tranquilos les suelen seguir días tranquilos, y a los días agitados, días agitados. La revisión de Rama Cont sobre las propiedades estadísticas de los rendimientos incluye la agrupación de la volatilidad y las colas pesadas entre los "hechos estilizados" que aparecen en acciones, índices, divisas y materias primas.

Para un trader, esto tiene dos consecuencias:

- **El mismo stop significa cosas distintas.** Un stop del 2% es amplio cuando el mercado se mueve 0.5% al día y estrecho cuando se mueve 2% al día.
- **El mismo lote significa un riesgo distinto.** Tu exposición por lote no cambia mientras el movimiento diario del mercado se triplica.

El tamaño ajustado por volatilidad intenta mantener constante el riesgo de cada operación: mide la velocidad actual del mercado y ajusta a ella el stop y el tamaño.

## El ATR: una regla para medir la velocidad del mercado

El Average True Range lo presentó J. Welles Wilder en 1978. El rango verdadero de una vela es la mayor de tres distancias: máximo menos mínimo, máximo menos el cierre anterior y cierre anterior menos mínimo. Las dos últimas capturan los gaps. El ATR es un promedio del rango verdadero, normalmente de 14 velas.

La receta habitual tiene dos pasos:

1. **Pon el stop en unidades de ATR**, por ejemplo a 2 × ATR de la entrada. El stop se amplía cuando el mercado se agita y se estrecha cuando se calma.
2. **Calcula el tamaño a partir de la distancia del stop**, para que una operación que toca el stop pierda una parte fija de la cuenta:

> Tamaño de la posición = (capital × % de riesgo) ÷ (distancia del stop × valor por unidad)

Con una cuenta de $10,000, un riesgo del 1% y un stop que vale $50 por lote, el tamaño es $100 ÷ $50 = 2 lotes. Si el ATR se duplica, el stop se duplica y el tamaño se reduce a la mitad, así que la pérdida prevista sigue siendo $100.

## El problema silencioso del lote fijo

El lote fijo tiene un segundo defecto que no tiene nada que ver con el mercado: tu cuenta cambia y el lote no. Toma un tamaño de lote elegido para que el stop cueste el 1% de una cuenta de $10,000. A medida que la cuenta se mueve, ese mismo lote arriesga:

| Cambio de la cuenta desde que elegiste el lote | Riesgo por operación con el mismo lote |
|---|---|
| −50% | 2.00% |
| −30% | 1.43% |
| −20% | 1.25% |
| −10% | 1.11% |
| +50% | 0.67% |
| +100% | 0.50% |

Un lote fijo arriesga más justo cuando la cuenta va perdiendo y menos cuando va ganando. Calcular el tamaño sobre el capital actual (tamaño de fracción fija) elimina esa deriva. Calcularlo según la volatilidad elimina la otra.

## Una simulación: tres formas de dimensionar las mismas operaciones

> **Simulación hipotética.** 1,000 historiales de precios sintéticos de 2,520 días de mercado (unos 10 años cada uno). La volatilidad alterna entre un régimen tranquilo (0.6% al día) y uno agitado (1.8% al día), con rachas de 60 días de media, y los movimientos tienen colas pesadas. Los stops y objetivos se revisan 8 veces al día y se ejecutan en la primera revisión que los supera, así que los saltos pueden pasarse del nivel. Las entradas son a cara o cruz, así que **ningún método tiene ventaja**. El objetivo está al doble de la distancia del stop, y la operación que no toca ninguno en 30 días se cierra. Sin costos.

Comparamos tres métodos sobre los mismos caminos de precio:

- **A, lote fijo:** stop a 2% de la entrada, lote calculado una sola vez para que el stop cueste el 1% de la cuenta inicial.
- **B, 1% de riesgo, stop fijo:** stop a 2% de la entrada, tamaño recalculado con el capital actual en cada operación.
- **C, 1% de riesgo, stop por ATR:** stop a 2 × ATR(14) de la entrada (una versión del ATR de cierre a cierre), tamaño según el capital actual y la distancia del stop.

### Cómo se comporta el stop

| Regla de stop | Duración mediana, tranquilo / agitado | Operaciones cerradas en 2 días, tranquilo / agitado | Operaciones cerradas por tiempo a los 30 días, tranquilo / agitado |
|---|---|---|---|
| Stop fijo del 2% (A y B) | 15 / 3 días | 2.7% / 39.7% | 20.4% / 1.4% |
| Stop de 2 × ATR (C) | 5 / 4 días | 24.6% / 34.2% | 1.7% / 4.2% |

Con el stop fijo, la misma estrategia se convierte en dos estrategias distintas: en las rachas tranquilas casi nunca llega al stop ni al objetivo, y una de cada cinco operaciones simplemente se queda sin tiempo; en las rachas agitadas, cuatro de cada diez terminan en dos días. El stop por ATR mantiene el comportamiento de la operación mucho más parecido entre regímenes. Para lograrlo, el método C operó una posición mediana de 1.07 veces el capital en las rachas tranquilas y de solo 0.41 veces en las agitadas.

### Lo que te cuesta una operación

| Método | Dispersión de resultados (desv. estándar, % del capital), tranquilo / agitado | Pérdidas mayores al 1.5% del capital, tranquilo / agitado | Peor pérdida individual, tranquilo / agitado |
|---|---|---|---|
| A, lote fijo | 1.61% / 2.98% | 13.3% / 22.9% | 10.8% / 86.7% |
| B, 1% de riesgo, stop fijo | 1.42% / 1.68% | 3.4% / 10.8% | 9.7% / 13.2% |
| C, 1% de riesgo, stop por ATR | 1.66% / 1.65% | 8.7% / 10.1% | 12.7% / 14.3% |

Destacan cuatro cosas:

- **Solo el método ATR mantuvo el riesgo estable.** La dispersión de resultados fue prácticamente idéntica en rachas tranquilas y agitadas con C, mientras que con el lote fijo fue 1.85 veces mayor en las agitadas.
- **El lote fijo reúne lo peor de ambos mundos.** Tuvo más pérdidas por encima del 1.5% y la cola más profunda: en un historial la cuenta se había reducido tanto que una sola operación costó el 86.7% de lo que quedaba. Su drawdown máximo en el percentil 95 fue de 67.0%, frente a 53.9% en B y 52.3% en C.
- **El ATR va con retraso.** Las pérdidas mayores al 1.5% de C en rachas tranquilas (8.7%) superan a las de B (3.4%). La razón es el promedio de 14 días: cuando una racha tranquila se vuelve agitada, el ATR sigue siendo pequeño durante un tiempo, el stop queda estrecho, el tamaño grande, y los primeros movimientos fuertes saltan por encima del stop. Cualquier estimación de volatilidad mira hacia atrás.
- **Ningún método creó una ventaja.** El resultado medio por operación quedó a ±0.004% de cero en los tres, y el drawdown máximo mediano rondó el 30% en todos los casos. El tamaño decide cómo se reparte el riesgo, no si la estrategia gana dinero.

## Qué dice la investigación

Ajustar por volatilidad no es solo una regla práctica de traders minoristas. Alan Moreira y Tyler Muir encontraron que las carteras que asumen menos riesgo cuando la volatilidad es alta lograron ratios de Sharpe más altos en el mercado de acciones, en varios factores de renta variable y en el carry trade de divisas, porque los cambios de volatilidad no venían acompañados de cambios proporcionales en los rendimientos esperados. Campbell Harvey y sus coautores de Man Group estudiaron la focalización de volatilidad en más de 60 activos, con datos diarios desde 1926 en algunos casos. Hallaron ratios de Sharpe más altos en activos de riesgo como acciones y crédito, un efecto insignificante en bonos, divisas y materias primas, y una reducción constante de la probabilidad de rendimientos extremos en sus activos.

La lectura justa de ambos estudios: ajustar por volatilidad hace el riesgo más parejo de forma fiable y, a veces, en algunos activos, también mejora el rendimiento ajustado por riesgo. No es una fuente de ventaja con la que puedas contar en cualquier mercado.

## Lista práctica

- **Calcula el tamaño a partir del stop, no por costumbre.** Decide primero el porcentaje de riesgo y deja que la distancia del stop fije el tamaño del lote.
- **Pon el stop donde está el ruido del mercado.** Un stop medido en ATR se adapta; un stop en pips fijos, no.
- **Recuerda que un stop no garantiza el precio.** Los gaps y los movimientos rápidos se ejecutan más allá. En nuestra simulación, incluso el mejor método tuvo pérdidas individuales de más del 12% del capital con un riesgo previsto del 1%.
- **Vigila el retraso.** Tras un salto repentino de la volatilidad, el ATR subestima el nuevo riesgo durante días. Algunos traders también limitan el tamaño cuando el ATR está inusualmente bajo.
- **Revisa el lote mínimo.** En una cuenta pequeña con un stop amplio por ATR, el lote más pequeño de tu bróker puede superar ya tu presupuesto de riesgo.
- **Haz el backtest con el tamaño que vas a operar.** Un backtest con lote fijo dice poco de un bot que calcula el tamaño según la volatilidad, y al revés.

En Period Trader, los backtests y los bots calculan el tamaño de cada operación a partir de la distancia del stop para que una operación que toca el stop pierda aproximadamente el porcentaje de riesgo que eliges (1% por defecto), y muchas de las estrategias integradas colocan ese stop como un múltiplo del ATR.

## Lecturas recomendadas

- Cont, R. (2001). "Empirical properties of asset returns: stylized facts and statistical issues." *Quantitative Finance*, 1(2), 223–236. [DOI 10.1080/713665670](https://doi.org/10.1080/713665670)
- Harvey, C. R., Hoyle, E., Korgaonkar, R., Rattray, S., Sargaison, M. y Van Hemert, O. (2018). "The Impact of Volatility Targeting." *The Journal of Portfolio Management*, 45(1), 14–33. [DOI 10.3905/jpm.2018.45.1.014](https://doi.org/10.3905/jpm.2018.45.1.014) · [PDF del autor](https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf)
- Moreira, A. y Muir, T. (2017). "Volatility-Managed Portfolios." *The Journal of Finance*, 72(4), 1611–1644. [DOI 10.1111/jofi.12513](https://doi.org/10.1111/jofi.12513)
- Wilder, J. W. (1978). *New Concepts in Technical Trading Systems*. Trend Research.
