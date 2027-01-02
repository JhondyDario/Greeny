# Para começar {empezar}
> Instalar o Greeny, ver se funciona e ganhar sua primeira conquista.

## O que é o Greeny {que-es}
O Greeny adiciona conquistas aos jogos do seu Switch. Enquanto você joga, ele observa o que acontece e, quando você cumpre uma meta, aparece um aviso com som. Ele também lê seus saves e reconhece o que você já tinha feito. Também funciona no PC, com um emulador: veja [Em um emulador](#emulador).

- **Ele só observa.** Não muda seus jogos nem seus saves.
- **É grátis.** Uma só pessoa faz, com a ajuda dos jogadores.
- **Funciona sem internet.** O que você ganha fica guardado no SD e é enviado quando a conexão volta.

## Do que você precisa {requisitos}
- Um Switch com **Atmosphère**.
- Um cartão SD com alguns megabytes livres.
- Seus próprios jogos. O Greeny não traz nenhum.
- A conta e o overlay do Tesla são opcionais.

## Instalar {instalar}
1. Baixe `greeny-x.y.z.zip` pelo site ou pelo GitHub.
2. Copie tudo o que vem nele para a raiz do cartão SD. Se perguntar, aceite substituir.
3. **Desligue o console e ligue de novo.** O modo de espera não basta: a parte que observa seus jogos começa junto com o console.
4. Abra o **Greeny** pelo menu de homebrew.

! Na primeira vez, o Greeny confere a instalação com você e diz se falta alguma coisa.

## Sua primeira conquista {primer-logro}
1. No Greeny, abra o menu com {L} e entre em **Buscar jogos** para ver quais têm conquistas.
2. Confira se a sua versão do jogo é a que a página dele pede. As conquistas ao vivo precisam dela.
3. Abra o jogo como sempre. Não precisa deixar o Greeny aberto.
4. Jogue. O aviso aparece no momento em que você cumpre a meta.
5. Quando o jogo salva, o Greeny olha seu save e cola os selos que você merece.

## Botões do app {botones}
Os botões que servem em cada tela aparecem sempre embaixo. Estes são os de **Meus jogos**:

| Botão | O que faz |
|---|---|
| {L} | Abre o menu |
| {R} | Entra no Cantinho do Greeny |
| {ZL} | Suas notificações |
| {ZR} | Seu perfil e ajustes rápidos: conta, volume, brilho e modo avião |
| {X} | Filtra os jogos |
| {Y} | Detalhes do jogo |
| {-} | Muda a visualização: carrossel, grade ou lista |

## Atualizar {actualizar}
O Greeny avisa quando há uma versão nova. Você também pode procurar em **Ajuda → Procurar atualização**: ela é baixada e instalada sozinha.

Se a versão mudar o sistema de conquistas, o app vai pedir para desligar e ligar o console.

# Os dois tipos de conquistas {logros}
> Ao vivo e de selo: o que são, quando aparecem e o que cada uma dá.

No site e no app eles aparecem abreviados: **LA** (Live Achievements) são as conquistas ao vivo e **SA** (Stamp Achievements), as de selo.

## Conquistas ao vivo {en-vivo}
![Você junta 100 moedas e o aviso aparece na hora](img/en/vivo.jpg 440x265)
Aparecem **enquanto você joga**, no instante em que cumpre a meta: juntar 100 moedas, vencer um chefe, passar de fase sem cair.

- Dão **pontos** (aumentam seu nível) e **moedas** para a Loja.
- Contam para o ranking de conquistas ao vivo.
- Precisam **da versão exata** do jogo indicada na página dele.

## Conquistas de selo {de-estampilla}
![O Greeny lê o save quando o jogo salva e cola o selo](img/en/estampilla.jpg 440x265)
Saem do **seu save**. Cada vez que o jogo salva, o Greeny lê o save e cola no seu Álbum um selo para cada coisa que você já fez, mesmo que tenha sido há anos.

- Muitos jogos têm aqui as mesmas conquistas que no Steam, no PlayStation ou no Xbox.
- As que você consegue jogando com o Greeny dão **pontos** para o seu nível. Não dão moedas.
- Elas têm um ranking próprio.
- Quase nunca dependem da versão do jogo.

## Qual é a diferença {diferencias}
| | Ao vivo | De selo |
|---|---|---|
| Quando aparecem | Na hora, enquanto você joga | Segundos depois que o jogo salva |
| De onde saem | Do que acontece na tela | Do seu save |
| Versão do jogo | A exata | Quase sempre qualquer uma |
| Dão | Pontos e moedas | Pontos |
| O que você fez antes conta | Não | Sim, como “de antes” |

Um jogo pode ter um tipo, o outro ou os dois.

## Por que uma conquista veio sem pontos {sin-puntos}
Porque a meta **já estava cumprida** quando o Greeny começou a observar. Se você abre um save que já tem 99 vidas, a conquista de 99 vidas aparece e fica na sua lista, mas sem pontos nem ranking: o Greeny não viu como você conseguiu.

Com os selos é igual: o que você já tinha entra no Álbum como **“de antes”**.

! Não dá para transformar uma conquista “de antes” em uma com pontos. Assim o ranking é justo para todos.

# O Álbum e os selos {estampillas}
> Como e quando o Greeny lê seus saves.

## Quando são colados {cuando}
- **Enquanto você joga.** Alguns segundos depois que o jogo salva, o Greeny lê o save e mostra os selos novos. Se forem mais de três, os outros aparecem juntos em um só aviso.
- **Muitos saem ao vivo.** Se o jogo salva sozinho, como ao terminar uma fase, chegar a um ponto de controle ou entrar em uma área, o aviso aparece na hora, sem fechar o jogo. Ele toca como uma conquista da sua medalha. Se o jogo só salva manualmente, salve você e espere alguns segundos.
- **Ao completar o Álbum de um jogo**, sai um selo dourado com o som da platina.
- **Ao fechar o jogo.** Ele olha de novo, caso tenha ficado algo.
- **Com o console parado.** Se você ficar no menu HOME, ele confere aos poucos os jogos que nunca olhou. O que você já tinha feito entra como “de antes”, com um único aviso que diz quantos são.

Salve o jogo para ganhar os selos: o Greeny só vê o que foi salvo.

! Se o console desligou bem na hora em que o Greeny lia um save, ele para de olhar enquanto você joga e os selos aparecem ao fechar o jogo. Para ele tentar de novo, apague `config/greeny/live_save.txt` do SD.

## É seguro para seus saves {seguro}
O Greeny **nunca escreve** em um save e nunca o envia para a internet. Enquanto você joga, ele lê o save sem abri-lo, para não atrapalhar o jogo. Ele guarda só a lista de selos.

## “De antes” e os que contam {de-antes}
- **De antes:** já estava no seu save quando o Greeny o viu pela primeira vez. Fica no Álbum, sem pontos nem ranking.
- **Novo:** você conseguiu jogando com o Greeny. Dá de 5 a 50 pontos, conforme a raridade.

Se aparecerem muitos de uma vez em muito pouco tempo, só contam os que dá para conseguir jogando de verdade: 4, mais um a cada 3 minutos de jogo. O resto fica como “de antes”. Por isso, copiar o save de outra pessoa não adianta nada.

## O que significam as cores {color-estampillas}
A cor de um selo mostra a dificuldade e quantos pontos ele dá.

| Cor | Dificuldade | Pontos |
|---|---|---|
| Verde | Fácil | até 10 |
| Azul | Normal | de 11 a 20 |
| Rosa | Difícil | de 21 a 30 |
| Dourado | Extremo | mais de 30 |

Você pode ver só os de uma dificuldade: no app, com {Y} dentro dos selos de um jogo; no site, com os botões de cor da página dele.

## Encontrar jogos no Álbum {filtros-album}
No app, aperte {X} para abrir os filtros: jogos em que você já tem selos, em que não tem nenhum, completos, por tipo, os que estão no seu console e a ordem. Com {Y} você busca por nome.

O site tem os mesmos filtros em **Álbum → Jogos com selos**.

## Desligar os selos {apagar-estampillas}
Em **Opções → No jogo** você pode desligar a leitura dos saves. Os que você já tem continuam lá.

# Pontos, nível e prêmios {puntos}
> Para que serve cada coisa que você ganha.

## O que cada coisa dá {que-da}
| O que você faz | Pontos | Moedas |
|---|---|---|
| Conquista ao vivo | Os da conquista | 5 |
| Selo novo | De 5 a 50 | — |
| Subir de nível | — | 25 |
| Ganhar uma medalha | — | 30 |
| Missões do Greeny | — | Conforme a missão |

## Níveis {niveles}
Os pontos aumentam seu nível. Cada nível pede 50 pontos a mais que o anterior: 50 para o primeiro, 100 para o segundo, 150 para o terceiro. Os primeiros chegam rápido e os altos dão trabalho.

## Bronze, prata e ouro {bronce-plata-oro}
A cor de uma conquista vem dos pontos: bronze até 10, prata até 25 e ouro acima disso.

## Platina {platino}
Você ganha a platina de um jogo quando tem **todas as conquistas ao vivo** ou **todos os selos** dele. Ela aparece no seu perfil.

## Moedas e Loja {monedas}
As moedas são gastas na **Loja**: temas de cor, música, fotos de perfil, frases e cartões para o aviso de conquista. Só se ganham jogando: não são vendidas por dinheiro.

## Rankings {rankings}
Os rankings são separados para que cada um compare a mesma coisa:

- **Conquistas ao vivo:** mundial, por país e entre amigos.
- **Selos:** igual, com os selos que você conseguiu jogando com o Greeny.
- **Ports e homebrew:** ficam à parte e não somam no ranking mundial.
- **Emulador:** as conquistas ao vivo e os selos do PC têm cada um o seu.

# Jogos e versões {juegos}
> O que significa o estado de cada jogo e por que a versão importa.

## Os estados {estados}
| Estado | O que quer dizer |
|---|---|
| Perfeito | A lista inteira foi testada |
| Jogável | Dá para jogar e ganhar conquistas; alguma pode ainda precisar de revisão |
| Em teste | Tem conquistas, mas elas podem falhar ou mudar |
| Não iniciado | Ainda não tem conquistas |
| Não jogável | Tentamos e por enquanto não dá |

## Por que a versão importa {version}
As conquistas ao vivo olham números dentro do jogo. Quando o jogo é atualizado, esses números mudam de lugar. Por isso cada jogo funciona com **uma versão exata**.

Se a sua for outra, ao abrir o jogo aparece **“Achievements off”**, e a página do jogo mostra qual versão é necessária. Os selos normalmente não têm esse problema.

## Pedir um jogo {pedir}
No app, em **Suporte → Pedir um jogo completo**. O pedido também aparece no Discord do Greeny, para que outros votem, e você recebe um aviso quando ele for revisado.

Se você tem esse jogo, pode ajudar a fazer as conquistas dele: veja [Criar conquistas](#buscador).

## Ports e homebrew {ports}
Um port tem conquistas se foi feito com o SDK do Greeny. Os que já estão prontos são baixados do **greeny-ports**, no GitHub. Os jogos comerciais usam a sua própria cópia.

- Coloque cada port na sua pasta: `sdmc:/switch/sm64/sm64.nro`. Sem espaços nem parênteses nos nomes.
- Abra segurando {R} ao iniciar um jogo, ou com um forwarder. **Pelo Álbum do console as conquistas não funcionam.**
- Se você mudar a pasta de lugar, apague o forwarder e crie outro.

# Conta e privacidade {cuenta}
> É opcional. Serve para ter perfil, rankings e amigos.

## Criar a conta e vincular o console {vincular}
1. Crie sua conta no site, em **Criar conta**.
2. No console, aperte {ZR} e escolha vincular. Aparecem um QR e um código de 6 letras.
3. Escaneie o QR com o celular, ou digite o código no site, em **Configurações → Console**.

## Enviar suas conquistas {sincronizar}
Com o console vinculado, o Greeny envia sozinho o que é novo quando você abre o app com internet. Para fazer à mão: **Opções → Conta → Sincronizar agora**.

Se você jogou sem internet, nada se perde.

## Quem vê seu perfil {privacidad}
Em **Opções → Conta → Quem vê seu perfil** você escolhe entre todos, quem você segue ou ninguém. Os outros veem um cadeado.

## Quais dados são enviados {datos}
Seu nome de usuário, as conquistas e os selos que você consegue e o tempo de jogo. Seus saves não são enviados. Não há anúncios, nada é vendido e você pode apagar sua conta quando quiser.

# Tesla {tesla}
> Ver suas conquistas sem sair do jogo. É opcional.

## Instalar e abrir {abrir-tesla}
O Greeny traz o próprio overlay. Para usar, você precisa do **Tesla** (ou de um menu compatível com os overlays dele) no console.

Com um jogo aberto, aperte {L} + baixo + {R3} e escolha **Greeny**. O overlay está em espanhol ou inglês.

## O que dá para ver {ver-tesla}
- A lista de conquistas do jogo, as que faltam primeiro, com o progresso.
- Os selos do jogo. Com {X} você alterna entre conquistas ao vivo e selos, se o jogo tiver os dois.
- Ajustes rápidos dos avisos.
- O buscador de valores (**Value finder**), se você o ligou.

# Em um emulador {emulador}
> O Greeny no Windows, com Eden, Citron, Citron Neo, Ryubing ou Kenji-NX.

## Preparar {emu-preparar}
É um programa à parte, `greeny.exe`, que abre junto com o emulador.

![F1 mostra suas conquistas sobre o jogo, sem sair dele](img/en/panel.jpg 440x248)

1. Extraia `greeny-pc-vX.Y.Z.zip` em qualquer pasta.
2. Abra o **greeny.exe** e aperte o botão verde embaixo à esquerda. Na primeira vez, escolha o programa do seu emulador. O Greeny liga a conexão por você e a desliga quando você o fecha.
3. Inicie um jogo. Ele conecta sozinho.

! Prefere fazer à mão? Ative o **GDB Stub**. No Eden e no Citron: **Emulation → Configure → General → Debug**, porta 6543. No Ryubing e no Kenji-NX: **Options → Settings → Debug**, porta 55555. Com ele ativado, os jogos ficam pretos até você abrir o Greeny.

## O que funciona em cada um {emu-trae}
| | Eden, Citron, Citron Neo | Ryubing, Kenji-NX |
|---|---|---|
| Conquistas ao vivo, com aviso e som | Sim | Sim |
| Painel sobre o jogo: F1, ou {L} + baixo + {R3} | Sim | Sim (Kenji-NX 2.0.5: F1) |
| Selos do seu save | Sim | Não |
| Sua conta do Greeny | Sim | Sim |

Outros emuladores não foram testados.

## Pontos e rankings {emu-puntos}
Os pontos de emulador ficam separados dos do console e têm seu próprio ranking. Os selos de emulador também: são contados, mas não dão pontos, porque um save no PC é fácil de editar.

## Não vejo os avisos {emu-aviso}
Jogue em janela ou em tela cheia sem bordas. Em tela cheia **exclusiva**, o Windows não deixa outro programa desenhar por cima: a conquista é salva e toca o som, mas você não a vê.

# Criar conquistas com o buscador {buscador}
> Ajude a fazer as conquistas de um jogo. Não precisa saber programar.

## Como funciona {idea}
Tudo o que você vê em um jogo (moedas, vidas, a fase) é um número guardado na memória. Para fazer uma conquista é preciso saber **onde** está esse número. O buscador o encontra por eliminação: você diz quanto vale agora, muda no jogo, diz quanto vale depois, e assim até sobrarem pouquíssimos lugares.

! Use sem conexão. O buscador só lê a memória; nunca a muda.

## Ligar {encender}
1. No app: **Ajuda → Crie conquistas com a gente**.
2. Aperte {Y} para ligar o buscador.
3. Abra o jogo e depois o Tesla: {L} + baixo + {R3}.
4. Entre em **Greeny → Value finder**.

![O buscador abre no Tesla, por cima do jogo](img/en/abrir.jpg 440x274)

## Encontrar um número {encontrar}
![Digite o número que você vê na tela](img/en/numero.jpg 440x273)
1. Escolha um número que você possa **ver e mudar** quando quiser, como as moedas.
2. Em **Type**, deixe **Unknown number** se não tiver certeza, ou `u32`, que é o mais comum.
3. Em **Number you see**, coloque o que aparece na tela e aperte **Start over**.
4. Volte ao jogo e faça o número mudar: pegue uma moeda.
5. Coloque o número novo e aperte **It's this number now**.
6. Repita os passos 4 e 5 até sobrarem **12 candidatos ou menos**.

Para colocar o número mais rápido:

| Botão | Muda de |
|---|---|
| Direcional | 1 em 1 |
| {L} {R} | 10 em 10 |
| {ZL} {ZR} | 100 em 100 |
| Analógico direito | 1.000 em 1.000 |
| {Y} {X} | 1.000.000 em 1.000.000 |

## Se você não vê o número {sin-numero}
Uma barra de vida ou de energia não mostra o número. Use **What did the number do?** e responda só se ele **mudou**, **não mudou**, **subiu** ou **desceu** desde o passo anterior.

## Coisas que acontecem uma vez só {antes-despues}
Para “venceu o chefe” ou “abriu a porta” use o tipo **Before and after**:

1. Antes de acontecer, aperte **Snapshot of before**. O estado da memória fica guardado.
2. Jogue um pouco sem que aconteça e escolha **Nothing new**. Faça isso várias vezes: elimina muitíssimos candidatos.
3. Faça acontecer e escolha **It happened**.
4. Se der para voltar atrás (carregar o save de antes), escolha **Back to before**.

## Procurar ponteiros {punteros}
O lugar onde está o número muda cada vez que você abre o jogo. Um **ponteiro** é um caminho fixo que sempre leva até ele. Vários seguidos formam uma **cadeia**:

```
main+0x1A2B3C0 -> 0x10 -> 0x58
```

Lê-se assim: “comece no jogo, siga por aqui, e aqui está o número”.

Quando sobrarem poucos candidatos, aperte **Find pointers**. Leva alguns minutos: você pode continuar jogando e voltar depois.

## Conferir cadeias {comprobar}
Uma cadeia pode funcionar hoje por acaso e falhar amanhã. **Check chains** diz quais são boas de verdade, e por isso é preciso fechar o jogo antes.

1. **Feche o jogo por completo** e abra de novo.
2. Carregue seu save e chegue **até onde o número aparece**. No menu principal, ele talvez ainda não exista.
3. Abra o buscador e coloque em **Number you see** o número **de agora**. Provavelmente já não é o mesmo de antes.
4. Aperte **Check chains**.

### O que o resultado quer dizer
| Cor e mensagem | O que fazer |
|---|---|
| Verde: “3 of 8 chains give the number!” | Pronto! Essas ficam guardadas e são enviadas sozinhas quando você abre o Greeny |
| Azul: “5 of 8 chains can be read” | Elas chegam a algum lugar, mas o número não bate. Mude no jogo e confira outra vez |
| Vermelho: “0 of 8 chains give the number” | Entre no save, onde o número aparece, e repita. Se continuar em 0, procure ponteiros de novo |

Com **Before and after** a mensagem muda: “3 of 8 chains say "it happened"” é bom se já aconteceu; “are as before” é bom se ainda não aconteceu.

! Faça isso duas ou três vezes, fechando o jogo a cada vez. Uma cadeia que aguenta três aberturas quase sempre é boa.

## As cores do buscador {colores}
| Cor | O que significa |
|---|---|
| Amarelo | Trabalhando, ou continue filtrando |
| Azul | Há cadeias: falta conferir |
| Verde | Terminado |
| Vermelho | Sobraram 0, ou houve um erro |
| Laranja | Você cancelou o passo; o que havia antes continua guardado |

## Se ficar em 0 {cero}
- O número que você colocou não era o daquele momento. Os candidatos de antes ficam guardados: corrija e repita.
- O tipo não era esse. Comece de novo com **Unknown number**, ou tente `f32`, que é para números com decimais.
- O jogo guarda outra coisa: 100 moedas podem ser “1 vida e 0 moedas”, e um tempo pode estar em quadros.
- Tente na tela onde o jogo **guarda** esse número, como o mapa ou o menu de pausa.

## Enviar o que você encontrou {enviar}
Quando a conferência sai verde, ela fica na fila e é enviada quando você abre o Greeny com internet. Você também pode ir em **Ajuda → Crie conquistas com a gente** e apertar {A}: escreva o que era (por exemplo, “moedas”) e envie.

Se o que você achou servir, você recebe um aviso, pontos do Greeny e a medalha **Rastreador**.

# Resolver problemas {problemas}
> Antes de tudo: Ajuda → Diagnóstico.

## Nenhuma conquista aparece {no-sale}
1. Abra **Ajuda → Diagnóstico**. Se algo estiver em vermelho, ali mesmo diz como resolver.
2. Você desligou e ligou o console depois de instalar? O modo de espera não basta.
3. Veja se o jogo tem conquistas em **Buscar jogos**.
4. Compare sua versão do jogo com a que a página dele pede.
5. Confira se os avisos estão ligados em **Opções → No jogo** e se você não desligou o Greeny para esse jogo.

## Aparece “Achievements off” {desactivados}
Sua versão do jogo não é a que as conquistas usam. Atualize o jogo para a versão da página dele. Se a sua for mais nova que a do Greeny, avise no Suporte: é preciso preparar as conquistas para essa versão.

## Os selos não aparecem {no-estampillas}
- **Salve** o jogo e espere alguns segundos.
- Se não aparecer nada, feche o jogo e espere no menu HOME: lá o Greeny olha de novo.
- Veja na página do jogo se ele tem selos.
- Se você usa vários perfis no console, jogue com o que tem o save.

## Minhas conquistas não são enviadas {no-suben}
Confira se o console está vinculado, se há internet e se o modo avião está desligado. Depois aperte **Opções → Conta → Sincronizar agora**: se algo falhar, ele diz o quê.

## Uma conquista não funciona {reportar}
Em **Suporte → Relatar conquista com problema**, escolha o jogo e a conquista. Todos os relatos são revisados e você recebe um aviso no app quando for corrigido.

# Para desenvolvedores {dev}
> Adicione conquistas ao seu homebrew ou mostre as do Greeny no seu projeto.

## Conquistas no seu jogo ou port {sdk}
O **SDK do Greeny** é um único arquivo em C, `greeny.h`, com licença MIT. Seu jogo conta o que acontece e o Greeny faz o resto:

```
greeny_begin("0500000000000001");
greeny_stat("stars", save.stars);
greeny_event("secret_room");
greeny_end();
```

Se o Greeny não estiver instalado, cada chamada não faz nada. O guia completo está no GitHub, na pasta `sdk`.

## Mostrar as conquistas no seu menu ou launcher {integrar}
O Greeny deixa arquivos de texto em `sdmc:/config/greeny/` que qualquer homebrew pode **ler**:

| Arquivo | O que traz |
|---|---|
| `unlocked/<ID>.txt` | As conquistas obtidas |
| `progress/<ID>.txt` | O progresso das que faltam |
| `info/<ID>.txt` | Nomes, descrições e pontos |
| `played/<ID>.txt` | A última vez que o jogo foi aberto |

Só pedimos que você coloque **“Achievements by Greeny”** e não escreva nesses arquivos. Os detalhes estão em `INTEGRATIONS.md`, no GitHub.

# Perguntas frequentes {preguntas}
> O que mais nos perguntam.

## Posso ser banido? {ban}
O Greeny não muda seus jogos, mas o risco está em usar um sistema modificado, com ou sem o Greeny. Use **emuMMC** e não conecte esse console aos servidores da Nintendo.

## Deixa o jogo lento? {rendimiento}
Não. Ele olha poucos números algumas vezes por segundo. Usa cerca de 1,6 MB da memória do sistema e nada da memória do jogo.

## Preciso do Tesla? {necesito-tesla}
Não. Os avisos aparecem do mesmo jeito. O Tesla só serve para ver a lista sem sair do jogo e para o buscador.

## Posso usar meu save de antes? {partida-vieja}
Sim. As conquistas ao vivo contam desde que o Greeny está instalado; o que você já tinha feito entra no Álbum como selos “de antes”.

## É código aberto? {codigo}
Em parte. O SDK é MIT e o overlay do Tesla é GPL-2.0. O resto é fechado para que o ranking seja justo.

## Funciona em emuladores? {emuladores}
Sim, no Windows, com Eden, Citron, Citron Neo, Ryubing e Kenji-NX. Os passos estão em [Em um emulador](#emulador).

## Funciona no Switch 2? {switch2}
Funciona onde o Atmosphère funciona, que hoje é a família do primeiro Switch: normal, Lite e OLED.
