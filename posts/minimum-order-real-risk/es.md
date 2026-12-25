Un bot configurado para arriesgar 0.1% por operación puede acabar arriesgando 0.42%. No es un fallo: el exchange tiene una orden mínima, y una cuenta pequeña puede pedir menos que eso. Desde la versión 1.1.462, Period Trader opera ese mínimo en una prueba en vivo y te muestra el riesgo que corres de verdad.[1] Aquí tienes el cálculo, paso a paso, y lo demás que cambió en las últimas siete versiones.

## De dónde sale el riesgo extra

Una **prueba en vivo** permite que una configuración prometedora opere con dinero real y en tamaño pequeño mientras sigue su prueba en papel. El riesgo predeterminado es 0.1% de la cuenta por operación, y la prueba se detiene y cierra su posición cuando pierde 1% de la cuenta.[8]

Imagina una cuenta hipotética de $100 y un stop a 4% de la entrada:

1. Arriesgar 0.1% significa perder unos $0.10 si salta el stop.
2. Con un stop a 4%, eso pide una orden de $2.50.
3. PeriodTrader Exchange no acepta órdenes de menos de $10.[1]

Hasta ahora esa orden no se enviaba, así que una prueba como esta podía seguir en marcha sin operar nunca. Ahora opera la orden más pequeña que acepta el exchange. La app deja un margen de 5% por si el precio se mueve, y la orden queda en unos $10.50. Con el stop a 4%, la pérdida ronda los $0.42, es decir, 0.42% de la cuenta.[8]

El ajuste sigue diciendo 0.1%. La operación arriesga unas cuatro veces más.

## El mismo ajuste en cuentas distintas

Estos casos hipotéticos usan 0.1% de riesgo y el límite predeterminado de 1% para la prueba. Las cifras salen de la función de tamaño de la versión 1.1.462, sin comisiones ni deslizamiento.[8]

| Cuenta | Distancia del stop | Orden que pide el riesgo | Orden que se opera | Riesgo real |
|---|---|---|---|---|
| $1,000 | 4% | $25.00 | $25.00 | 0.10% |
| $250 | 4% | $6.25 | unos $10.50 | 0.17% |
| $100 | 2% | $5.00 | unos $10.50 | 0.21% |
| $100 | 4% | $2.50 | unos $10.50 | 0.42% |
| $50 | 4% | $1.25 | unos $10.50 | 0.84% |
| $50 | 6% | $0.83 | ninguna | sería 1.26% |

Cuanto más pequeña es la cuenta y más lejos está el stop, más se separa el riesgo real del que elegiste. En la última fila no hay operación: un solo stop perdería más de lo que puede perder la prueba entera.

Hay otro motivo por el que una prueba puede no operar. Un bot usa como máximo 25% de la cuenta por posición, así que una orden de $10.50 necesita unos $42 en la cuenta.[8]

> El límite total de la prueba no crece con la orden. Con 0.1% por operación, hacen falta diez stops completos para llegar a 1%. Con 0.42%, el tercero ya lo supera.

Tenlo en cuenta al juzgar el resultado. Una prueba que termina tras tres pérdidas dice muy poco sobre la estrategia.

## Qué mirar en la tarjeta del bot

- **Opera la orden mínima:** la tarjeta muestra el tamaño aproximado de la orden y el riesgo real junto al porcentaje que elegiste. También recibes un aviso.
- **La prueba no puede operar:** la orden mínima rompe uno de los dos límites anteriores, y la tarjeta te dice cuál.
- **Orden no enviada:** cuando la orden de un bot no sale, la tarjeta ahora explica el motivo.[1]

Si el riesgo real es mayor del que quieres, no tienes que iniciar la prueba. Si ya está en marcha, al detenerla desde la tarjeta también se cierra su posición abierta. Recuerda que la cifra supone que el stop se ejecuta a su precio. Las comisiones se suman aparte, y en un mercado rápido la ejecución puede ser peor.

## Más apalancamiento no reduce el riesgo

El apalancamiento ahora aparece junto al riesgo al crear un bot, con el máximo propio de ese mercado. Si escribes un número mayor, el formulario lo baja hasta el límite, y el chat de IA lo rechaza.[1]

Es tentador pensar que el apalancamiento resuelve el problema de una cuenta pequeña. No es así. Cambia el margen que se aparta y lo cerca que queda la liquidación. No cambia el tamaño de la operación ni baja la orden mínima de $10 del exchange.

## Una cuenta demo con 10,000 dólares virtuales

Cada usuario tiene ahora una cuenta demo que sigue precios reales del mercado. Está en **Brokers y exchanges**, ya conectada, y es la misma en tu PC y en tu teléfono. Puedes elegirla para operar desde el gráfico, para un nuevo bot de investigación o para un despliegue. Siempre lleva la marca Demo y nunca envía órdenes a un exchange.[2]

Puedes reiniciarla a $10,000 hasta cinco veces al día. Antes, detén sus bots y cierra las operaciones demo que tengan abiertas. El reinicio elimina las posiciones y órdenes demo abiertas, también en el teléfono.[2][8]

La tabla de arriba deja una advertencia. Con $10,000, un riesgo de 0.1% y un stop a 4% piden una orden de $250, así que el mínimo de $10 nunca estorba. En una cuenta real de $100, sí. Si piensas operar con poco dinero, practica con los tamaños de orden que usarías de verdad. Si no, la demo te esconderá este problema.

## Otros cambios que conviene conocer

- **Stops y objetivos verificados:** las operaciones abiertas de los bots muestran si su stop y su objetivo están confirmados en el bróker o exchange, y recibes un aviso si eso cambia. La verificación solo lee: nunca coloca ni modifica una orden.[6]
- **La revisión de estabilidad funciona en PeriodTrader Exchange:** esta revisión vuelve a probar una configuración con ajustes un poco distintos, y hay que superarla antes de una prueba en vivo. En todos los bots de ese exchange aparecía "no disponible". Esos bots se revisan de nuevo por sí solos.[3][8]
- **Las pruebas en papel conservan su lugar:** si inicias una a mano con una configuración que perdió en mercados similares, ya no se detiene a los pocos minutos. Sigue hasta aprobar o fallar con sus propias operaciones.[4]
- **Hyperliquid está en pausa:** por ahora no puedes conectarlo ni usarlo para nuevos bots, despliegues u órdenes manuales. Las cuentas ya conectadas se siguen mostrando, y puedes cerrar posiciones y cambiar stops y objetivos.[4]
- **Decision AI ya no está:** se eliminaron sus comprobaciones, consejos y ajustes. Si contabas con esa función, revisa el riesgo configurado en tus bots.[1]
- **Un nuevo chat de IA:** muestra los pasos mientras trabaja, presenta los backtests en una tarjeta con la curva de saldo y ofrece dos niveles, Bajo y Medio, con un costo parecido por pregunta.[1][2]
- **Arreglos menores:** puedes actualizar desde la pantalla de inicio de sesión, las estrategias enviadas para traducir ya nos llegan, y un corte breve del exchange durante la investigación omite una prueba en vez de enviar un reporte de error.[5][7]

## Fuentes

- [1] [Period Trader v1.1.462](https://github.com/Nesmill/period-trader/releases/tag/v1.1.462)
- [2] [Period Trader v1.1.461](https://github.com/Nesmill/period-trader/releases/tag/v1.1.461)
- [3] [Period Trader v1.1.460](https://github.com/Nesmill/period-trader/releases/tag/v1.1.460)
- [4] [Period Trader v1.1.459](https://github.com/Nesmill/period-trader/releases/tag/v1.1.459)
- [5] [Period Trader v1.1.458](https://github.com/Nesmill/period-trader/releases/tag/v1.1.458)
- [6] [Period Trader v1.1.457](https://github.com/Nesmill/period-trader/releases/tag/v1.1.457)
- [7] [Period Trader v1.1.456](https://github.com/Nesmill/period-trader/releases/tag/v1.1.456)
- [8] Reglas de tamaño, límites y valores predeterminados leídos directamente en la app, versión 1.1.462.
