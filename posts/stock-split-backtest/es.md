¿Nvidia perdió 90% de su valor en un fin de semana de junio de 2024? El precio en pantalla pasó de US$1,208.88 en el cierre del viernes a US$121.79 en el del lunes.[1][2] En realidad, la acción había subido 0.7%. Entre un cierre y otro, cada acción se convirtió en diez.[3] Quien leyó la noticia lo sabe. Un backtest alimentado con precios sin ajustar no, y va a registrar un desplome que nadie vivió.

## Cambió el precio, no la posición

Un split mueve el número de acciones y el precio de cada una en direcciones opuestas. La guía para inversionistas de FINRA lo explica sin rodeos: el valor total de tus acciones es el mismo que antes.[4] El split inverso hace lo mismo al revés: menos acciones, cada una a un precio más alto.

En un gráfico sin ajustar, ese cambio contable parece un rendimiento. Esto es lo que mostraría cada proporción aunque el mercado no se moviera ni un centavo.

| Split | El precio se multiplica por | Rendimiento falso en los datos sin ajustar |
| --- | --- | --- |
| 2 por 1 | 0.5 | −50.0% |
| 4 por 1 | 0.25 | −75.0% |
| 10 por 1 | 0.1 | −90.0% |
| Inverso, 1 por 5 | 5 | +400.0% |
| Inverso, 1 por 12 | 12 | +1,100.0% |

Los inversos merecen más desconfianza. Un desplome falso hace que una estrategia en largo parezca rota, así que sales a buscar el error. Una ganancia falsa la hace parecer brillante, y casi nadie audita su mejor operación.

## Lo que le hace a un backtest

Imagina una posición larga hipotética: 100 acciones a US$1,000, con un precio que se mantiene plano durante un split de 10 por 1. El inversionista real termina con 1,000 acciones a US$100, sin ganar ni perder. Un simulador que todavía cree tener 100 acciones registra una pérdida de US$90,000. El caso contrario es una posición hipotética de US$1,500: 10,000 acciones a US$0.15. Tras un split inverso de 1 por 12 con el mercado plano, ese mismo simulador muestra una ganancia de US$16,500.

El daño no se queda en una operación, porque los indicadores recuerdan los precios viejos:

- **Medias móviles.** En el ejemplo del precio plano, la media simple de 50 sesiones sigue en US$982 el primer día a US$100. El precio pasa 49 sesiones por debajo de ella: una tendencia bajista hecha solo de velas viejas.
- **ATR.** Supón que el rango verdadero de la acción era de US$20 constantes antes del split y de US$2 después. Solo el salto puede llevar un ATR simple de 14 sesiones de US$20 a unos US$83 el día del split. Un stop a dos ATR quedaría a unos US$166 de una acción que vale US$100.
- **Stops.** En una posición larga, un stop que siga en la escala anterior se activa en la primera vela después de un split normal.

Así, una sola vela mala puede dejarte una pérdida falsa, una racha de señales falsas y varias semanas de posiciones mal calculadas.

## El precio ajustado arregla los rendimientos y esconde otra cosa

El remedio habitual es ajustar hacia atrás: multiplicar cada precio anterior al split por la proporción correspondiente. La documentación de Yahoo usa 0.5 para un split de 2 por 1 y 5 para uno inverso de 1 por 5.[5] El salto falso desaparece y los rendimientos porcentuales vuelven a tener sentido.

El problema es que los precios viejos ya no son los que la gente pagó. Boxlight, una empresa que cotiza en el Nasdaq, muestra hasta dónde puede llegar eso. Completó cuatro splits inversos entre junio de 2023 y junio de 2026: 1 por 8, 1 por 5, 1 por 6 y 1 por 6.[6][7][8][9] Si los multiplicas, obtienes 1,440. El cierre del 31 de diciembre de 2021, ajustado por splits en Yahoo, es de US$1,987.20.[10] Divídelo entre 1,440 y recuperas el cierre real de ese día: US$1.38.

El quinto, de 1 por 12, está previsto para el 29 de diciembre de 2026.[11] Cuando los proveedores de datos lo apliquen, ese mismo cierre de 2021 debería aparecer cerca de US$23,846. Y nada de lo que pasó en 2021 habrá cambiado.

Ahora piensa en una regla que diga "operar solo acciones de más de US$5". Con datos ajustados, acepta una acción que cotizaba a US$1.38. La deja pasar por splits que todavía no habían ocurrido, y eso es una forma de [sesgo de anticipación](https://periodtrader.com/blog/lookahead-survivorship-bias?lang=es). Lo mismo afecta a cualquier cosa que midas en dólares o en acciones: filtros de precio mínimo, niveles redondos, comisiones por acción y tamaño de posición. Con US$10,000 hipotéticos compras 8 acciones enteras de Nvidia a US$1,208.88, pero 82 al precio ajustado de US$120.89. Una comisión por acción se cobraría sobre unas diez veces más acciones de las reales.

Una regla práctica: usa precios ajustados por splits para los rendimientos y los indicadores, y los precios originales para lo que dependa de cuánto costaba la acción ese día.

## Los dividendos van aparte

"Ajustado" no significa lo mismo en todas partes. En Yahoo, la columna de cierre está ajustada por splits, mientras que el cierre ajustado también incluye los dividendos.[5][12] TradingView recalcula los precios históricos después de un split, pero el ajuste por dividendos es una opción del gráfico que activas tú.[13][14]

Las dos opciones pueden ser razonables. Mezclarlas, no. Si tus entradas usan la apertura y tus salidas usan un cierre ajustado por dividendos, una parte del resultado sale de comparar dos escalas distintas. Elige una sola base para los cuatro precios de la vela y anótala junto al resultado.

## Revisa tus datos en cinco pasos

1. **Haz una lista de los saltos grandes entre sesiones.** Marca cada cambio entre el cierre y la apertura siguiente que pase, por ejemplo, de 40% en cualquier dirección.
2. **Compara la proporción.** Divide el precio nuevo entre el anterior. Los cierres de Nvidia dan 0.1007, casi exactamente una décima parte. Un resultado cercano a 0.5, 0.25, 5 o 12 también es sospechoso.
3. **Confírmalo en la fuente.** Busca el anuncio o el documento oficial de la empresa. Un desplome real también puede caer cerca de una proporción redonda, así que no corrijas una vela solo por el número.
4. **Revisa el volumen.** El volumen en acciones necesita el ajuste inverso. Si solo se corrigió el precio, los filtros de volumen van a saltar igual el día del split.
5. **Repite la prueba sin las operaciones afectadas.** Si el resultado depende de una de ellas, primero tienes que resolver un problema de datos; la estrategia viene después.

En Period Trader, abre los detalles de un backtest y elige **Ver en el gráfico** para ver las operaciones registradas. Si estás probando una acción, empieza por la mayor ganadora y la mayor perdedora, y compara sus fechas con el historial de splits de la empresa.

## Las órdenes reales piden el mismo cuidado

Los niveles de precio guardados también caducan. La regla de FINRA para sus firmas miembro dice que una orden pendiente sobre una acción que pasa por un split inverso debe cancelarse. En los splits normales, ajusta algunas órdenes abiertas y exceptúa otras, entre ellas las órdenes de venta abiertas; las que se rigen por las reglas de una bolsa quedan fuera de esa parte.[15] Tu bróker puede manejarlo de otra forma, así que pregúntale antes de que llegue la fecha. Si un bot guarda su propio stop u objetivo en un archivo, ese número no se ajusta solo.

Antes de confiar en el backtest de una acción, busca su mayor salto entre sesiones. O se movió el mercado, o alguien cambió el tamaño de la unidad.

## Fuentes

- [1] [Yahoo Finance: Nvidia tras su split de 10 por 1](https://ca.finance.yahoo.com/nvidia-stock-rises-after-10-for-1-stock-split-204412528.html)
- [2] [Yahoo Finance: historial de precios de NVDA](https://finance.yahoo.com/quote/NVDA/history/)
- [3] [Nvidia: anuncio del split, mayo de 2024](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2025)
- [4] [FINRA: guía sobre los splits de acciones](https://www.finra.org/investors/insights/piece-by-piece-guide-stock-splits)
- [5] [Yahoo: qué es el cierre ajustado](https://help.yahoo.com/kb/SLN28256.html)
- Documentos de Boxlight en la SEC: [6] [junio de 2023](https://www.sec.gov/Archives/edgar/data/1624512/000110465923070796/tm2318483d1_ex99-1.htm), [7] [febrero de 2025](https://www.sec.gov/Archives/edgar/data/1624512/000162828025005314/boxl-reversestocksplitexx9.htm), [8] [diciembre de 2025](https://www.sec.gov/Archives/edgar/data/1624512/000162828025058104/boxl-reversestocksplitexx9.htm), [9] [junio de 2026](https://www.sec.gov/Archives/edgar/data/0001624512/000121390026070452/ea029502501ex99-1.htm), [11] [diciembre de 2026](https://www.sec.gov/Archives/edgar/data/0001624512/000143774926040619/ex_1060305.htm)
- [10] [Yahoo Finance: historial de precios de BOXL](https://finance.yahoo.com/quote/BOXL/history/), consultado el 23 de diciembre de 2026
- [12] [Ian D. Gow: rendimientos de acciones en Yahoo Finance](https://iangow.github.io/notes/published/yahoo-returns.html)
- TradingView: [13] [splits de acciones](https://www.tradingview.com/support/solutions/43000765406/), [14] [ajuste por dividendos](https://www.tradingview.com/support/solutions/43000590597-how-to-adjust-data-for-dividends/)
- [15] [FINRA, regla 5330: ajuste de órdenes](https://www.finra.org/rules-guidance/rulebooks/finra-rules/5330)
