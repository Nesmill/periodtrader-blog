Desde nuestra última publicación de producto salieron cincuenta actualizaciones (1.1.381 a 1.1.430). La novedad más grande es **PeriodTrader Exchange**, una cuenta que abres dentro de la app. Hyperliquid trae conexión con billetera y los tipos de orden completos en el gráfico, MT5 trae un inicio de sesión integrado y una forma de gestionar varias operaciones como una, y los bots por capas reciben un stop por drawdown. Aquí va lo que cambió, por tema.

## PeriodTrader Exchange: una cuenta dentro de la app (1.1.400 a 1.1.428)

PeriodTrader Exchange funciona con tecnología de Whop. La abres desde la pantalla de Broker con una casilla y tu licencia de PeriodTrader la conecta, sin claves API. Whop custodia el dinero (la cuenta es custodial), y los perpetuos que operas ahí son los de Hyperliquid.

### Qué puedes hacer con ella

- **Depositar** por cripto (eliges la red y la moneda, y envías a una sola dirección con código QR) o por transferencia bancaria tras una verificación de identidad única. **Retirar** con la página de pagos de Whop.
- **Operar perpetuos** de cripto, acciones y materias primas desde el gráfico. La lista de mercados muestra solo los mercados que PeriodTrader Exchange ofrece de verdad, con nombres cortos como BTC-USDC o TSLA-USDC.
- **Comprar tokens de acciones** por monto en USD desde la nueva sección Acciones de la lista de mercados (Apple, Tesla, Nvidia, SPY, QQQ y más). Al elegir una acción se abre su gráfico: velas del perpetuo de esa acción, más líneas amarillas con el precio propio del token, la compra y la venta estimadas tras el spread y tu precio promedio. La app indica que comprar y luego vender un token de acción cuesta cerca de 3% ida y vuelta, y los bots y la investigación nunca usan los tokens de acciones.

Cuando llega un depósito recibes un aviso en la app, un mensaje en tu chat de Whop y un correo. La barra superior muestra el saldo, las posiciones y el P&L no realizado en cuanto la cuenta está abierta, y las protecciones de riesgo cuentan los depósitos y retiros como dinero que se mueve, no como pérdidas de trading.

### Billetera vs saldo de trading

La cuenta tiene dos bolsillos: la **billetera** paga los tokens de acciones y el **saldo de trading** financia los perpetuos. Al principio, cada orden de perpetuos podía sacar su propio dinero de la billetera, y cada movimiento costaba cerca de $1.24 sin avisar. Desde la 1.1.427 eso ya no pasa. El gráfico muestra ambos saldos con un botón **Mover fondos**: mueve una vez lo que piensas operar, y una orden que el saldo de trading no cubre no se envía y te dice por qué. El panel de la cuenta también indica la comisión de trading (0.145% por ejecución al momento de escribir esto), para que la incluyas en tus cálculos de costos.

## Hyperliquid: conexión con billetera, cada tipo de orden y USDC en la app completa

- **Conecta con tu billetera** (Phantom, MetaMask o Rabby) en lugar de escribir claves. Si tu billetera nunca ha usado Hyperliquid, ves una guía de depósito con imágenes y la página sigue sola cuando llega el primer depósito.
- **Perpetuos de acciones y materias primas** se pueden operar junto a los de cripto.
- **Cada tipo de orden desde el ticket del gráfico** (1.1.413): Market, Limit, Stop y Stop-limit. Una orden limit puede llevar SL/TP, que Hyperliquid coloca cuando se ejecuta; en las órdenes stop y stop-limit el ticket avisa de antemano que Hyperliquid no permite SL/TP en ellas. Las órdenes pendientes se pueden mover o cancelar desde el gráfico.
- **Añadir a una posición abierta** (1.1.414 y 1.1.415): una orden a mercado en la misma dirección sobre tu propia posición ahora se suma a ella, como en Bybit, y también en Binance y Bitunix. En Hyperliquid, un SL/TP puesto en la adición mueve los niveles de la posición completa; en Bitunix los SL/TP se ajustan a la posición completa, y en Binance los SL/TP existentes ya cubren el tamaño añadido y una adición no puede moverlos.
- **USDC, con el nombre que usa el exchange**: los pares se leen BTC-USDC en vez de BTCUSDT, y los saldos, las tarjetas de bots, el diario de operaciones y los resultados de cada bot muestran el resultado neto y las comisiones en USDC.
- **Gráficos más estables**: los mercados tranquilos ya no saltan a "Velas sin verificar".

Las operaciones en Hyperliquid a través de PeriodTrader llevan una **comisión de PeriodTrader de 0.05% por ejecución** desde la 1.1.407 (antes era 0.03%). La apruebas en tu billetera, y los backtests y los precios de break-even la incluyen. Sin la aprobación tus órdenes se envían igual, sin la comisión.

### Ventajas de socio

Iniciar sesión con Bybit, abrir una cuenta de PeriodTrader Exchange con al menos $10, o conectar Hyperliquid con tu billetera (comisión aprobada y al menos $10 en la cuenta) ahora desbloquea las ventajas de socio: hasta 4 bots de investigación extra en el plan gratuito y 200 créditos de IA cada 7 días para crear estrategias e indicadores con IA. Los créditos que no uses no se acumulan, y las ventajas no se suman entre socios.

## MT5: inicia sesión desde la app y gestiona operaciones como una

- **Inicio de sesión integrado**: Broker > MetaTrader 5 te deja buscar tu bróker, elegir el servidor e iniciar sesión con tu número de cuenta y tu contraseña. Desde la 1.1.416 la cuenta se usa de inmediato en la barra superior, los gráficos y los bots. También puedes cambiar a otra cuenta o desconectarla, lo que espera a que no haya ningún bot de MT5 corriendo ni ninguna operación abierta. Mientras no hay una cuenta de MT5 conectada, MT5 se oculta de la lista de símbolos, las listas de seguimiento y el mapa de calor.
- **Cada símbolo que ofrece tu bróker** (1.1.383): forex, metales, índices, acciones, ETF, energías y CFD de cripto, con búsqueda por categoría, no solo la Observación del mercado de MetaTrader. Si abres uno que aún no está cargado, la app lo carga por ti.
- **Gestionar como una operación** (1.1.381): haz clic derecho en el gráfico para tratar varias compras (o ventas) manuales de MT5 en un símbolo como una sola operación, con un precio medio, un SL/TP y un cierre. Una operación manual nueva que agregues recibe el SL y el TP del grupo en un segundo. Las operaciones de los bots nunca se incluyen.

## Bots por capas: un stop por drawdown y cestas más inteligentes

Los bots por capas (de promediado) añaden entradas cuando el precio va en contra de la primera, así que el peor caso de la cesta es lo que hay que vigilar. Novedades:

- **Stop por drawdown** (1.1.390): cierra cada capa cuando la cuenta ha caído un % fijado desde que se abrió la cesta, y luego sigue operando con la siguiente señal. Los bots por capas nuevos usan 50% salvo que elijas otro nivel, y 0 lo apaga. El backtest aplica la misma regla, así que la investigación muestra su efecto.
- **TP de la cesta en tu unidad** (1.1.397): %, pips, ticks, puntos, distancia en precio o dinero sobre la cesta completa, o Auto. En forex, el TP y la distancia entre capas ahora se prueban como fracciones del movimiento diario típico de cada mercado; antes, valores de tamaño cripto (unos 330 pips en EURUSD) dejaban las cestas abiertas por semanas.
- **Trailing de la primera entrada**: cuando la primera entrada gana la cantidad de ATR elegida, se quita su TP y el stop sigue al precio. Si otra capa se ejecuta primero, el trailing se apaga.
- **Arreglos**: las cestas en corto ahora abren con un bracket en corto, las adiciones vuelven a funcionar después de una adición rechazada y en cada cesta nueva, las adiciones del tamaño mínimo guardan un margen de 5% sobre el mínimo del exchange, y un bot que encuentra un mejor backtest solo cambia cuando la cesta completa se ha cerrado.

## Investigación: valores por defecto más seguros y un solo número

- **Apalancamiento 3x por defecto** (1.1.385): los bots de investigación cripto nuevos usan 3x salvo que elijas otro, desde el formulario o el chat de IA. Antes, un bot creado sin elegir podía hacer el backtest a 100x, donde un movimiento de cerca de 0.5% liquida la operación antes del stop de la propia estrategia. En Ajustes → Apalancamiento por defecto pones tu propio valor.
- **El saldo de tu cuenta**: los bots de investigación hacen el backtest con el saldo de tu cuenta (redondeado al siguiente 1,000) salvo que le pidas otro monto a la IA.
- **Un solo mejor resultado** (1.1.386): la tarjeta, el panel lateral y Detalles muestran el mismo mejor backtest y el mismo PnL %.
- **Todas las configuraciones probadas** (1.1.389): un bot que ya probó cada configuración permitida lo dice, con **Ampliar barrido** y **Cambiar con la IA**, en vez de repetir backtests idénticos. La lista de backtests junta las copias idénticas en una sola fila.
- **Ver en el gráfico** vuelve a dibujar las entradas y salidas de un backtest, cambia al mercado del propio backtest y ahora también funciona en la investigación de prop firms.

## Diario, gráfico y arreglos del día a día

- **Diario de operaciones para cada cuenta** (1.1.422): MT5, Bybit, Binance, Hyperliquid y PeriodTrader Exchange, una a la vez o lado a lado, cada una en su moneda. Las demás cuentas cargan en segundo plano.
- **Reproducción de velas**: oculta las velas siguientes y reprodúcelas una a una para practicar la lectura del gráfico.
- **Terminal web**: los bots del navegador pueden usar la orden Trailing Stop propia de la plataforma (TopstepX), y la investigación de prop firms prueba esa misma orden.
- **Structured Earn**: notificaciones de Windows cuando el bot de Earn entra, falla o liquida; Earn en Bybit vuelve a invertir después de filtrar los productos solo para VIP.
- **Arranque**: la ventana abre de inmediato con una pantalla de carga. Las instalaciones nuevas empiezan en español, y el chat de IA responde en el idioma en que escribes.

## Lo que se eliminó

OKX, Bitget y BingX ya no están disponibles: los bots que los usaban muestran un error y nunca operan, y tus datos guardados se conservan. También se eliminó el trading Ultra swarm.

> El hilo común: más lugares para operar desde una sola app y menos sorpresas silenciosas. Las comisiones y los movimientos de dinero se indican de antemano, las cestas por capas tienen un stop firme y la investigación ya no arranca con valores por defecto riesgosos.
