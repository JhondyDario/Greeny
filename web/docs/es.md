# Empezar {empezar}
> Instalar Greeny, ver que funciona y sacar tu primer logro.

## Qué es Greeny {que-es}
Greeny añade logros a los juegos de tu Switch. Mientras juegas mira lo que pasa y, cuando cumples una meta, sale un aviso con su sonido. También lee tus partidas guardadas y reconoce lo que ya habías hecho. También funciona en la PC, con un emulador: mira [En un emulador](#emulador).

- **Solo mira.** No cambia tus juegos ni tus partidas.
- **Es gratis.** Lo hace una sola persona, con ayuda de los jugadores.
- **Funciona sin internet.** Lo que ganas se guarda en la SD y se sube cuando vuelves a tener conexión.

## Lo que necesitas {requisitos}
- Una Switch con **Atmosphère**.
- Una tarjeta SD con unos cuantos megas libres.
- Tus propios juegos. Greeny no trae ninguno.
- La cuenta y el overlay de Tesla son opcionales.

## Instalar {instalar}
1. Descarga `greeny-x.y.z.zip` desde la web o desde GitHub.
2. Copia todo lo que trae a la raíz de la tarjeta SD. Si pregunta, acepta reemplazar.
3. **Apaga la consola y vuelve a encenderla.** Suspender no basta: la parte que mira tus juegos arranca con la consola.
4. Abre **Greeny** desde el menú de homebrew.

! La primera vez, Greeny revisa la instalación contigo y te dice qué falta, si falta algo.

## Tu primer logro {primer-logro}
1. En Greeny, abre el menú con {L} y entra en **Buscar juegos** para ver cuáles tienen logros.
2. Comprueba que tu versión del juego es la que pide su página. Los logros en vivo la necesitan.
3. Abre el juego como siempre. No hay que dejar Greeny abierto.
4. Juega. El aviso sale en el momento en que cumples la meta.
5. Cuando el juego guarda, Greeny mira tu partida y pega las estampillas que te tocan.

## Botones de la app {botones}
Los botones que sirven en cada pantalla salen siempre abajo. Estos son los de **Mis juegos**:

| Botón | Qué hace |
|---|---|
| {L} | Abre el menú |
| {R} | Entra en My Room, el cuarto de Greeny |
| {ZL} | Tus avisos |
| {ZR} | Tu perfil y ajustes rápidos: cuenta, volumen, brillo y modo avión |
| {X} | Filtra los juegos |
| {Y} | Detalles del juego |
| {-} | Cambia la vista: carrusel, cuadrícula o lista |

## Actualizar {actualizar}
Greeny avisa cuando hay una versión nueva. También puedes buscarla en **Ayuda → Buscar actualización**: se descarga e instala sola.

Si la versión trae cambios en el sistema de logros, la app te pedirá apagar y encender la consola.

# Los dos tipos de logros {logros}
> En vivo y de estampilla: qué son, cuándo salen y qué da cada uno.

En la web y en la app los verás abreviados: **LA** (Live Achievements) son los logros en vivo y **SA** (Stamp Achievements), los de estampilla.

## Logros en vivo {en-vivo}
![Juntas 100 monedas y el aviso sale en ese momento](img/es/vivo.jpg 440x265)
Salen **mientras juegas**, en el instante en que cumples la meta: juntar 100 monedas, vencer a un jefe, pasar un nivel sin caer.

- Dan **puntos** (suben tu nivel) y **monedas** para la Tienda.
- Cuentan para el ranking de logros en vivo.
- Necesitan **la versión exacta** del juego que indica su página.

## Logros de estampilla {de-estampilla}
![Greeny lee la partida cuando el juego guarda y pega la estampilla](img/es/estampilla.jpg 440x265)
Salen de **tu partida guardada**. Cada vez que el juego guarda, Greeny la lee y pega en tu Álbum una estampilla por cada cosa que ya hiciste, aunque fuera hace años.

- Muchos juegos traen aquí los mismos logros que tienen en Steam, PlayStation o Xbox.
- Las que consigues jugando con Greeny dan **puntos** para tu nivel. No dan monedas.
- Tienen su propio ranking.
- Casi nunca dependen de la versión del juego.

## En qué se diferencian {diferencias}
| | En vivo | De estampilla |
|---|---|---|
| Cuándo salen | En el momento, mientras juegas | Segundos después de que el juego guarda |
| De dónde salen | De lo que pasa en pantalla | De tu partida guardada |
| Versión del juego | La exacta | Casi siempre cualquiera |
| Dan | Puntos y monedas | Puntos |
| Cuentan lo de antes | No | Sí, como «de antes» |

Un juego puede tener de un tipo, del otro o de los dos.

## Por qué un logro salió sin puntos {sin-puntos}
Porque la meta **ya estaba cumplida** cuando Greeny empezó a mirar. Si abres una partida que ya tiene 99 vidas, el logro de 99 vidas sale y queda en tu lista, pero sin puntos ni ranking: Greeny no vio cómo lo conseguiste.

Con las estampillas pasa lo mismo: lo que ya tenías se pega en tu Álbum como **«de antes»**.

! No se puede convertir un logro «de antes» en uno con puntos. Así el ranking es justo para todos.

# El Álbum y las estampillas {estampillas}
> Cómo y cuándo lee Greeny tus partidas.

## Cuándo se pegan {cuando}
- **Mientras juegas.** Unos segundos después de que el juego guarda, Greeny lee la partida y te enseña las estampillas nuevas. Si son más de tres, las demás salen juntas en un solo aviso.
- **Muchas salen en vivo.** Si el juego guarda solo, como al pasar un nivel, abrir un punto de control o entrar a una zona, el aviso sale ahí mismo, sin cerrar el juego. Suena como un logro de su medalla. Si el juego solo guarda a mano, guarda tú y espera unos segundos.
- **Al completar el Álbum de un juego** sale una estampilla dorada con el sonido del platino.
- **Al cerrar el juego.** La mira otra vez, por si quedó algo.
- **Con la consola en reposo.** Si te quedas en el menú HOME, revisa poco a poco los juegos que nunca ha mirado. Lo que ya habías hecho entra como «de antes», con un solo aviso que te dice cuántas son.

Guarda la partida para que salgan: Greeny solo ve lo que quedó guardado.

! Si la consola se apagó justo cuando Greeny leía una partida, deja de mirar mientras juegas y las estampillas salen al cerrar el juego. Para que lo intente otra vez, borra `config/greeny/live_save.txt` de la SD.

## Es seguro para tus partidas {seguro}
Greeny **nunca escribe** en una partida y nunca la sube a internet. Mientras juegas la lee sin abrirla, así no le estorba al juego. Solo guarda la lista de estampillas.

## «De antes» y las que cuentan {de-antes}
- **De antes:** ya estaba en tu partida cuando Greeny la vio por primera vez. Se queda en tu Álbum, sin puntos ni ranking.
- **Nueva:** la conseguiste jugando con Greeny. Da de 5 a 50 puntos según lo rara que sea.

Si en muy poco tiempo aparecen muchas de golpe, solo cuentan las que se pueden sacar jugando: 4, más una por cada 3 minutos de juego. El resto queda como «de antes». Es para que copiar la partida de otra persona no sirva de nada.

## Qué significan los colores {color-estampillas}
El color de una estampilla dice qué tan difícil es y cuántos puntos da.

| Color | Dificultad | Puntos |
|---|---|---|
| Verde | Fácil | hasta 10 |
| Azul | Normal | de 11 a 20 |
| Rosa | Difícil | de 21 a 30 |
| Dorado | Extremo | más de 30 |

Puedes ver solo las de una dificultad: en la app, con {Y} dentro de las estampillas de un juego; en la web, con los botones de color de su página.

## Encontrar juegos en el Álbum {filtros-album}
En la app, pulsa {X} para abrir los filtros: juegos donde ya tienes estampillas, donde no tienes ninguna, completos, por tipo, los que están en tu consola y el orden. Con {Y} buscas por nombre.

En la web están los mismos filtros en **Álbum → Juegos con estampillas**.

## Apagar las estampillas {apagar-estampillas}
En **Opciones → En el juego** puedes apagar la revisión de partidas. Las que ya tienes se quedan.

# Puntos, nivel y premios {puntos}
> Para qué sirve cada cosa que ganas.

## Qué da cada cosa {que-da}
| Lo que haces | Puntos | Monedas |
|---|---|---|
| Logro en vivo | Los del logro | 5 |
| Estampilla nueva | De 5 a 50 | — |
| Subir de nivel | — | 25 |
| Ganar una medalla | — | 30 |
| Misiones de Greeny | — | Según la misión |

## Niveles {niveles}
Los puntos suben tu nivel. Cada nivel pide 50 puntos más que el anterior: 50 para el primero, 100 para el segundo, 150 para el tercero. Los primeros llegan rápido y los altos cuestan.

## Bronce, plata y oro {bronce-plata-oro}
El color de un logro sale de sus puntos: bronce hasta 10, plata hasta 25 y oro por encima.

## Platino {platino}
Consigues el platino de un juego cuando tienes **todos sus logros en vivo** o **todas sus estampillas**. Sale en tu perfil.

## Monedas y Tienda {monedas}
Las monedas se gastan en la **Tienda**: temas de color, música, fotos de perfil, frases y tarjetas para el aviso de logro. Solo se ganan jugando: no se compran con dinero.

## Rankings {rankings}
Hay rankings separados para que cada uno compare lo suyo:

- **Logros en vivo:** mundial, por país y entre amigos.
- **Estampillas:** igual, con las estampillas que conseguiste jugando con Greeny.
- **Ports y homebrew:** van aparte y no suman al ranking mundial.
- **Emulador:** los logros en vivo y las estampillas de la PC tienen cada uno el suyo.

# Juegos y versiones {juegos}
> Qué significa el estado de cada juego y por qué importa la versión.

## Los estados {estados}
| Estado | Qué quiere decir |
|---|---|
| Perfecto | Se probó la lista entera |
| Jugable | Se puede jugar y sacar logros; puede quedar alguno por revisar |
| En prueba | Tiene logros, pero pueden fallar o cambiar |
| Sin empezar | Todavía no tiene logros |
| No jugable | Se intentó y por ahora no se puede |

## Por qué importa la versión {version}
Los logros en vivo miran números dentro del juego. Cuando el juego se actualiza, esos números cambian de sitio. Por eso cada juego funciona con **una versión exacta**.

Si la tuya es otra, al abrir el juego sale **«Logros desactivados»** y en la página del juego ves qué versión hace falta. Las estampillas no suelen tener este problema.

## Pedir un juego {pedir}
En la app, en **Soporte → Pedir un juego completo**. Lo que pides sale también en el Discord de Greeny, para que otros lo voten, y te llega un aviso cuando se revisa.

Si tienes ese juego, puedes ayudar a hacer sus logros: mira el tema [Crear logros](#buscador).

## Ports y homebrew {ports}
Un port tiene logros si se hizo con el SDK de Greeny. Los que ya están listos se descargan de **greeny-ports**, en GitHub. Los juegos comerciales usan tu propia copia.

- Pon cada port en su carpeta: `sdmc:/switch/sm64/sm64.nro`. Sin espacios ni paréntesis en los nombres.
- Ábrelo manteniendo {R} al abrir un juego, o con un forwarder. **Desde el Álbum de la consola los logros no funcionan.**
- Si mueves la carpeta, borra el forwarder y créalo otra vez.

# Cuenta y privacidad {cuenta}
> Es opcional. Sirve para tener perfil, ranking y amigos.

## Crear la cuenta y vincular la consola {vincular}
1. Crea tu cuenta en la web, en **Crear cuenta**.
2. En la consola, pulsa {ZR} y elige vincular. Sale un QR y un código de 6 letras.
3. Escanea el QR con el teléfono, o escribe el código en la web, en **Ajustes → Consola**.

## Subir tus logros {sincronizar}
Con la consola vinculada, Greeny sube lo nuevo solo cuando abres la app con internet. Para hacerlo a mano: **Opciones → Cuenta → Sincronizar ahora**.

Si jugaste sin internet no se pierde nada.

## Quién ve tu perfil {privacidad}
En **Opciones → Cuenta → Quién ve tu perfil** eliges entre todos, a quienes sigues o nadie. A los demás les sale un candado.

## Qué datos se suben {datos}
Tu usuario, los logros y estampillas que consigues y el tiempo de juego. Tus partidas no se suben. No hay anuncios, no se vende nada y puedes borrar tu cuenta cuando quieras.

# Tesla {tesla}
> Ver tus logros sin salir del juego. Es opcional.

## Instalar y abrir {abrir-tesla}
Greeny trae su propio overlay. Para usarlo necesitas **Tesla** (o un menú compatible con sus overlays) instalado en la consola.

Con un juego abierto, pulsa {L} + abajo + {R3} y elige **Greeny**.

## Qué puedes ver {ver-tesla}
- La lista de logros del juego, los que faltan primero, con su progreso.
- Las estampillas del juego. Con {X} pasas de los logros en vivo a las estampillas y al revés, si el juego tiene ambos.
- Ajustes rápidos de los avisos.
- El **Buscador de valores**, si lo encendiste.

# En un emulador {emulador}
> Greeny en Windows, con Eden, Citron, Citron Neo, Ryubing o Kenji-NX.

## Prepararlo {emu-preparar}
Es un programa aparte, `greeny.exe`, que se abre junto al emulador.

![Con F1 ves tus logros sobre el juego, sin salir de él](img/en/panel.jpg 440x248)

1. Descomprime `greeny-pc-vX.Y.Z.zip` en cualquier carpeta.
2. Abre **greeny.exe** y pulsa el botón verde de abajo a la izquierda. La primera vez eliges el programa de tu emulador. Greeny enciende la conexión por ti y la apaga cuando lo cierras.
3. Pon un juego. Se conecta solo.

! ¿Prefieres hacerlo a mano? Activa el **GDB Stub**. En Eden y Citron: **Emulation → Configure → General → Debug**, puerto 6543. En Ryubing y Kenji-NX: **Options → Settings → Debug**, puerto 55555. Con él encendido, el juego se queda en negro hasta que abras Greeny.

## Qué funciona en cada uno {emu-trae}
| | Eden, Citron, Citron Neo | Ryubing, Kenji-NX |
|---|---|---|
| Logros en vivo, con aviso y sonido | Sí | Sí |
| Panel sobre el juego: F1, o {L} + abajo + {R3} | Sí | Sí (Kenji-NX 2.0.5: F1) |
| Estampillas de tu partida | Sí | No |
| Tu cuenta de Greeny | Sí | Sí |

Otros emuladores no se han probado.

## Puntos y rankings {emu-puntos}
Los puntos de emulador van aparte de los de consola y tienen su propio ranking. Las estampillas de emulador también: se cuentan, pero no dan puntos, porque una partida en la PC es fácil de editar.

## No veo los avisos {emu-aviso}
Juega en ventana o en pantalla completa sin bordes. En pantalla completa **exclusiva**, Windows no deja que otro programa dibuje encima: el logro se guarda y suena, pero no lo ves.

# Crear logros con el buscador {buscador}
> Ayuda a hacer los logros de un juego. No hace falta saber programar.

## Cómo funciona {idea}
Todo lo que ves en un juego (monedas, vidas, el nivel) es un número guardado en la memoria. Para hacer un logro hay que saber **dónde** está ese número. El buscador lo encuentra por descarte: le dices cuánto vale ahora, lo cambias en el juego, le dices cuánto vale después, y así hasta que quedan muy pocos sitios.

! Úsalo sin conexión. El buscador solo lee la memoria; nunca la cambia.

## Encenderlo {encender}
1. En la app: **Ayuda → Crea logros con nosotros**.
2. Pulsa {Y} para encender el buscador.
3. Abre el juego y luego Tesla: {L} + abajo + {R3}.
4. Entra en **Greeny → Buscador de valores**.

![El buscador se abre en Tesla, encima del juego](img/es/abrir.jpg 440x274)

## Encontrar un número {encontrar}
![Escribe el número que ves en pantalla](img/es/numero.jpg 440x273)
1. Elige un número que puedas **ver y cambiar** cuando quieras, como las monedas.
2. En **Tipo**, deja **No sé el número** si no estás seguro, o `u32`, que es el más común.
3. En **Número que ves**, pon lo que sale en pantalla y pulsa **Empezar de cero**.
4. Vuelve al juego y haz que cambie: coge una moneda.
5. Pon el número nuevo y pulsa **Ahora vale este número**.
6. Repite los pasos 4 y 5 hasta que queden **12 candidatas o menos**.

Para poner el número rápido:

| Botón | Cambia |
|---|---|
| Cruceta | 1 en 1 |
| {L} {R} | 10 en 10 |
| {ZL} {ZR} | 100 en 100 |
| Stick derecho | 1,000 en 1,000 |
| {Y} {X} | 1,000,000 en 1,000,000 |

## Si no ves el número {sin-numero}
Una barra de vida o de energía no enseña su número. Usa **¿Qué pasó con el número?** y responde solo si **cambió**, **no cambió**, **subió** o **bajó** desde el paso anterior.

## Cosas que pasan una sola vez {antes-despues}
Para «venció al jefe» o «abrió la puerta» usa el tipo **Antes y después**:

1. Antes de que pase, pulsa **Foto de antes**. Se guarda cómo está la memoria.
2. Juega un poco sin que pase y marca **Nada nuevo**. Hazlo varias veces: quita muchísimas candidatas.
3. Haz que pase y marca **Ya pasó**.
4. Si puedes volver atrás (cargar la partida de antes), marca **Volvió a como estaba**.

## Buscar punteros {punteros}
El sitio donde está el número cambia cada vez que abres el juego. Un **puntero** es un camino fijo que siempre lleva hasta él. Varios seguidos forman una **cadena**:

```
main+0x1A2B3C0 -> 0x10 -> 0x58
```

Se lee así: «empieza en el juego, sigue por aquí, y aquí está el número».

Cuando queden pocas candidatas, pulsa **Buscar punteros**. Tarda unos minutos: puedes seguir jugando y volver luego.

## Comprobar cadenas {comprobar}
Una cadena puede funcionar hoy por casualidad y fallar mañana. **Comprobar cadenas** dice cuáles son buenas de verdad, y por eso hay que cerrar el juego primero.

1. **Cierra el juego del todo** y vuelve a abrirlo.
2. Carga tu partida y llega **hasta donde se ve el número**. En el menú principal, el número puede no existir todavía.
3. Abre el buscador y pon en **Número que ves** el número **de ahora**. Seguramente ya no es el mismo de antes.
4. Pulsa **Comprobar cadenas**.

### Qué quiere decir el resultado
| Color y mensaje | Qué hacer |
|---|---|
| Verde: «¡3 de 8 cadenas dan el número!» | ¡Listo! Se guardan esas y se suben solas al abrir Greeny |
| Azul: «5 de 8 cadenas se pueden leer» | Llegan a algún sitio, pero el número no coincide. Cámbialo en el juego y comprueba otra vez |
| Rojo: «0 de 8 cadenas dan el número» | Entra a la partida, donde se ve el número, y repite. Si sigue en 0, busca punteros otra vez |

Con **Antes y después** el mensaje cambia: «3 de 8 cadenas dicen "ya pasó"» es bueno si ya pasó; «están como antes» es bueno si todavía no ha pasado.

! Hazlo dos o tres veces, cerrando el juego cada vez. Una cadena que aguanta tres aperturas casi siempre es buena.

## Los colores del buscador {colores}
| Color | Qué significa |
|---|---|
| Amarillo | Trabajando, o sigue filtrando |
| Azul | Hay cadenas: falta comprobarlas |
| Verde | Terminado |
| Rojo | Quedaron 0, o hubo un error |
| Naranja | Cancelaste el paso; lo de antes sigue guardado |

## Si se queda en 0 {cero}
- El número que escribiste no era el de ese momento. Se guardan las candidatas de antes: corrígelo y repite.
- El tipo no era ese. Empieza de cero con **No sé el número**, o prueba `f32`, que es para números con decimales.
- El juego guarda otra cosa: 100 monedas pueden ser «1 vida y 0 monedas», y un tiempo puede ir en cuadros.
- Prueba en la pantalla donde el juego **guarda** ese número, como el mapa o el menú de pausa.

## Enviar lo que encontraste {enviar}
Cuando la comprobación sale en verde, queda en cola y se sube al abrir Greeny con internet. También puedes ir a **Ayuda → Crea logros con nosotros** y pulsar {A}: escribe qué era (por ejemplo, «monedas») y envíalo.

Si tu aporte sirve, te llega un aviso y ganas puntos de Greeny y la medalla **Rastreador**.

# Solucionar problemas {problemas}
> Lo primero: Ayuda → Diagnóstico.

## No sale ningún logro {no-sale}
1. Abre **Ayuda → Diagnóstico**. Si algo está en rojo, ahí mismo dice cómo arreglarlo.
2. ¿Apagaste y encendiste la consola después de instalar? Suspender no basta.
3. Mira si el juego tiene logros en **Buscar juegos**.
4. Compara tu versión del juego con la que pide su página.
5. Mira que los avisos estén encendidos en **Opciones → En el juego**, y que no apagaras Greeny para ese juego.

## Sale «Logros desactivados» {desactivados}
Tu versión del juego no es la que usan los logros. Actualiza el juego a la versión de su página. Si la tuya es más nueva que la de Greeny, avísanos en Soporte: hay que preparar los logros para esa versión.

## No aparecen estampillas {no-estampillas}
- **Guarda** la partida y espera unos segundos.
- Si no sale nada, cierra el juego y espera en el menú HOME: ahí Greeny la mira otra vez.
- Mira en su página que el juego tenga estampillas.
- Si usas varios perfiles de la consola, juega con el que tiene la partida.

## No se suben mis logros {no-suben}
Mira que la consola esté vinculada, que haya internet y que el modo avión esté apagado. Luego pulsa **Opciones → Cuenta → Sincronizar ahora**: si algo falla, te dice qué.

## Un logro no funciona {reportar}
En **Soporte → Reportar un logro que no funciona**, elige el juego y el logro. Se revisan todos y te avisamos en la app cuando se arregle.

# Para desarrolladores {dev}
> Añade logros a tu homebrew o enseña los de Greeny en tu proyecto.

## Logros en tu juego o port {sdk}
El **SDK de Greeny** es un solo archivo en C, `greeny.h`, con licencia MIT. Tu juego cuenta lo que pasa y Greeny hace lo demás:

```
greeny_begin("0500000000000001");
greeny_stat("stars", save.stars);
greeny_event("secret_room");
greeny_end();
```

Si Greeny no está instalado, cada llamada no hace nada. La guía completa está en GitHub, en la carpeta `sdk`.

## Enseñar los logros en tu menú o launcher {integrar}
Greeny deja archivos de texto en `sdmc:/config/greeny/` que cualquier homebrew puede **leer**:

| Archivo | Qué trae |
|---|---|
| `unlocked/<ID>.txt` | Los logros conseguidos |
| `progress/<ID>.txt` | El progreso de los que faltan |
| `info/<ID>.txt` | Nombres, descripciones y puntos |
| `played/<ID>.txt` | La última vez que se abrió |

Solo se pide poner **«Achievements by Greeny»** y no escribir en esos archivos. El detalle está en `INTEGRATIONS.md`, en GitHub.

# Preguntas frecuentes {preguntas}
> Lo que más nos preguntan.

## ¿Me pueden banear? {ban}
Greeny no cambia tus juegos, pero el riesgo está en usar un sistema personalizado, con Greeny o sin él. Usa **emuMMC** y no conectes esa consola a los servidores de Nintendo.

## ¿Pone lento el juego? {rendimiento}
No. Mira unos pocos números unas cuantas veces por segundo. Usa alrededor de 1.6 MB de memoria del sistema y nada de la del juego.

## ¿Necesito Tesla? {necesito-tesla}
No. Los avisos salen igual. Tesla solo sirve para ver la lista sin salir del juego y para el buscador.

## ¿Puedo usar mi partida de antes? {partida-vieja}
Sí. Los logros en vivo cuentan desde que Greeny está instalado; lo que ya habías hecho entra en el Álbum como estampillas «de antes».

## ¿Es de código abierto? {codigo}
En parte. El SDK es MIT y el overlay de Tesla es GPL-2.0. El resto está cerrado para que el ranking sea justo.

## ¿Funciona en emuladores? {emuladores}
Sí, en Windows, con Eden, Citron, Citron Neo, Ryubing y Kenji-NX. Los pasos están en [En un emulador](#emulador).

## ¿Funciona en Switch 2? {switch2}
Funciona donde funciona Atmosphère, que hoy es la familia de la primera Switch: normal, Lite y OLED.
