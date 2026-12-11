En la semana desde nuestro último artículo de producto salieron diecisiete actualizaciones, de la 1.1.431 a la 1.1.447. La mayoría cierran la distancia entre lo que prueba la investigación y lo que realmente opera un bot: los bots de investigación de fondeo ahora operan la configuración exacta y el tamaño en contratos que mejor resultaron, los bots de navegador tienen un flujo de órdenes más seguro con el botón **ENTRAR AHORA**, y la investigación de cripto dimensiona las posiciones como lo hace el bot en vivo. Esto es lo que cambió, agrupado por tema.

## Los bots de fondeo operan lo que probó la investigación (1.1.435 a 1.1.447)

La investigación de fondeo busca configuraciones que pasen las reglas del reto de una firma de fondeo. Hasta ahora, el bot que activabas desde esa investigación podía terminar operando una configuración más simple que la que quedó en primer lugar. Eso está corregido.

- **La configuración n.º 1, con todas sus reglas.** El bot de investigación de fondeo ahora despliega la mejor configuración de la investigación con su filtro de tendencia diaria, tamaño de recuperación, stop diario y parada al llegar al objetivo. La tarjeta del bot y el Top 3 indican qué configuración está desplegada y, cuando se omite una superior, por qué. Ninguna configuración se omite sin aviso.
- **El tamaño en contratos forma parte de la búsqueda.** Cada configuración de contratos fijos se prueba desde 1 contrato hasta el límite de la firma para la cuenta, y el bot opera el tamaño que mejor aprobó. El tamaño aparece en el Top 3, en la tarjeta del bot y en la confirmación de activación.
- **Los dólares salen del contrato de tu cuenta.** Los resultados de fondeo ahora se calculan con el contrato de la propia cuenta de fondeo (por ejemplo MNQ a $2 por punto), no con los valores CFD del mercado que genera las señales. Los resultados calculados a la manera anterior muestran un aviso con un botón para volver a ejecutar, y el bot no se despliega desde ellos. Además, al iniciar la app ya no se escriben los valores de contrato de tu bróker MT5 en la investigación de fondeo en curso.
- **Retos cortos.** La investigación de fondeo puede probar retos de dos y tres días de trading y los ordena por operaciones cerradas ganadoras en intentos no superpuestos.
- **Ver en el gráfico, lado a lado.** Para una configuración de fondeo desplegada, Ver en el gráfico muestra su backtest con líneas discontinuas junto a las operaciones reales del bot con líneas continuas. La reproducción usa exactamente la configuración probada, con contratos enteros, comisiones de la firma y el cierre diario.
- **Cambios más seguros.** Un bot activo solo puede cambiar a una configuración aprobada mejor después de que la app verifica la cuenta, el instrumento y que no haya posiciones abiertas ni órdenes pendientes. Los bots detenidos siguen detenidos.

El chat de IA también comprueba que el mercado de señales de fondeo exista en tu bróker MT5 antes de proponer una investigación, y cuando falta el historial de señales la tarea sugiere un mercado con datos en lugar de fallar sin aviso.

## Bots de navegador: un intento de orden por señal y ENTRAR AHORA (1.1.433 a 1.1.447)

Los bots de navegador operan plataformas web como TopstepX a través de la Terminal web de la app. Los cambios de esta semana los hacen más predecibles cuando algo sale mal.

### Un intento y después solo lectura

Un bot de navegador automático hace **un solo intento de orden por señal**. Dentro de ese intento puede pulsar una vez más solo si la lista de órdenes de la plataforma no muestra ninguna orden de la primera pulsación. Después, el bot nunca vuelve a enviar una orden por sí solo para esa señal: solo lee la lista de órdenes. Mientras una ejecución no esté confirmada, el bot bloquea nuevas entradas hasta que la lectura de la plataforma, o tu propia revisión en la tarjeta, lo aclare.

### ENTRAR AHORA para entradas perdidas

Cuando la orden de una señal falla, la plataforma cerró la sesión, la orden no se ejecuta o faltaban precios al cerrar la vela, la tarjeta guarda esa entrada durante 6 velas (el mismo día) y muestra cuánto se movió el precio desde la señal. Un toque en **ENTRAR AHORA** envía una orden con el tamaño, el stop y el objetivo del propio bot; **DESCARTAR** la quita. No se ofrece cuando los límites del bot, su horario o el precio (que ya pasó el stop o el objetivo) no permiten la entrada.

### Correcciones importantes

- Una vela se juzga solo con sus precios finales. Antes, un bot podía juzgar una vela uno o dos segundos antes de que cerrara, con un precio de más temprano en esa vela.
- Una orden ejecutada ya no se registra como "límite de pérdida diaria alcanzado" solo porque la respuesta de la IA mencionó el límite.
- Un corte corto de precios se reintenta cada 20 segundos. El bot avisa una sola vez y solo si el corte dura 2 minutos o si una vela cierra mientras tanto.
- **La ejecución con IA vuelve como una opción explícita.** Puedes elegirla en la tarjeta del bot o al activar un bot de investigación de fondeo. Usa créditos de IA; los nuevos bots en modo Script nunca recurren a IA de pago, y la ejecución por script en TopstepX requiere un driver verificado.

## Investigación de cripto: más mercados y un tamaño más cercano al real (1.1.432 a 1.1.447)

- **Más perpetuos.** La investigación y el despliegue en PeriodTrader Exchange ahora funcionan en todos los mercados perpetuos listados. La investigación también reconoce los perpetuos de margen cruzado listados en el exchange principal de Hyperliquid, como NEAR, ENA, STRK y ZEC, con sus propias reglas de tamaño y apalancamiento. Los mercados cuya garantía o reglas no se pueden verificar siguen bloqueados, con el motivo a la vista, y no se sustituyen por resultados simulados.
- **El límite de exposición del 25%.** Los bots de cripto en vivo limitan cada posición al 25% de la cuenta. La investigación de cripto ahora aplica el mismo límite, para que los resultados coincidan con lo que el bot operaría en Hyperliquid, PeriodTrader Exchange, Bybit y Binance.
- **24 estrategias iniciales nuevas.** También puedes guardar una investigación en pausa, sin iniciar un proceso, y revisar una revisión concreta de una estrategia personalizada antes de usarla.
- **Investigación de recuperación.** El modo de recuperación puede comparar estrategias compatibles en SOLUSDT con 90 días de velas de 15 minutos y una parada al llegar a un drawdown del 4% desde el máximo. Las nuevas pruebas de recuperación pueden detener un ciclo sin terminar el backtest completo; los resultados anteriores conservan su parada original y no se mezclan.
- **Estado claro.** Una investigación fallida ya no parece inactiva: la lista y los detalles muestran por qué se detuvo. Cuatro estrategias que aún no pueden usar las reglas de tamaño de orden del exchange se omiten en la investigación de exchange en lugar de fallar en cada prueba.
- **Mínimos del exchange.** Cuando una orden de cripto con riesgo pequeño queda por debajo del valor mínimo de orden del exchange, se sube a ese mínimo si sigue dentro del límite de riesgo del bot; si no, la entrada se omite con un motivo claro.
- **Pruebas de rangos desde el chat.** Puedes pedirle al chat de IA que pruebe rangos de take-profit, stop-loss y trailing en estrategias compatibles. Aprobar el cambio inicia una revisión de investigación y no modifica las operaciones abiertas.

> La investigación solo sirve si describe lo que el bot realmente hará. Los valores del contrato, el límite de exposición, los mínimos del exchange y las comisiones ahora se modelan igual en ambos lados.

## Teléfonos y la Terminal web (1.1.441 a 1.1.446)

- **Iniciar sesión vincula tu teléfono.** Un teléfono que inicia sesión con tu cuenta de PeriodTrader ahora se conecta a tu PC automáticamente con acceso completo. Los administras o eliminas en Configuración → Cuenta → Teléfonos; los antiguos códigos de vinculación desaparecen. La app del teléfono con inicio de sesión seguía en pruebas privadas cuando llegó esta función.
- **Consulta tu Terminal web en el iPhone.** Puedes compartir una página de TopstepX ya abierta con un iPhone vinculado. La función sigue desactivada hasta que la habilitas en la PC, y eliges solo ver o permitir el desplazamiento. Desde esta vista el teléfono no puede pulsar controles del sitio, escribir ni enviar órdenes.

## Gráfico y confiabilidad diaria (1.1.431 a 1.1.446)

- **El tamaño de posición cuenta las comisiones.** El tamaño del ticket de órdenes ahora incluye las comisiones de la plataforma, así que el riesgo que eliges las incluye.
- **Cerrada significa fuera.** Una posición que cierras en la app sale de la lista de posiciones, del gráfico y de las tarjetas de bots en cuanto la plataforma confirma el cierre.
- **Una copia por carpeta de datos.** Una segunda copia de la app con los mismos datos ahora no arranca, así que dos copias no pueden operar los mismos bots dos veces.
- **MT5 sigue conectado** cuando los procesos de la app se cierran a la fuerza en grupo.
- **Un gráfico más ordenado.** Un ticket compacto, un aviso de saldo que puedes ocultar y el historial de velas sin confirmar como un pequeño indicador History en lugar de un aviso.
- **Fondos de Exchange.** Ajustes y el gráfico comparten los controles de depósitos y transferencias, y un movimiento de billetera aparece como completado solo cuando se confirma su recibo.
- **Sin reportes falsos.** Cerrar la app mientras corre una investigación ya no envía reportes de error.

## Créditos de IA

La versión 1.1.447 prepara una nueva asignación: 5,000 créditos de IA cada mes que se recargan automáticamente, más 2,000 créditos de ventajas para cualquier función de IA, mostrados en números enteros. Las nuevas cantidades dependen de una actualización del servidor, así que la actualización de Windows por sí sola no cambia tu cuota.

## Revisa tu versión

Ajustes muestra tu versión instalada y un botón para buscar actualizaciones al momento. Cada cambio de este artículo también aparece en las notas de novedades de la app, en inglés y en español.
