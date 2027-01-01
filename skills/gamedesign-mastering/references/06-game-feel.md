# Game feel

Feedback de acerto melhora o jogo mesmo quando o jogador não percebe por quê. Tem dose: em excesso cansa e dá dor de cabeça. Fontes: André Cardoso (vídeo lido quadro a quadro), respostas do thread, Daniel Holden, Kevin Ngo, Nagi, condz, Artun, Harukjan.

## Camadas, uma por vez

Sobre a mesma cena de combate, some uma camada de cada vez e compare:

1. feedback do ataque (rastro, flash, som);
2. reação do inimigo (recuo, pisca, deforma);
3. tremor de câmera;
4. feedback de UI (número, barra, ícone);
5. mudança de câmera (aproximação, enquadramento do golpe).

Feche com um antes e depois. Somar tudo de uma vez esconde qual camada está ajudando.

## Reação do alvo antes da animação do ataque

Relato do Nagi sobre um vídeo de 64 segundos do desenvolvedor coreano FoundDogsMind (não testado aqui; o vídeo não foi assistido, só o texto): um golpe triplo de espada em pixel art ganha peso com dez camadas somadas uma a uma, sem trocar um quadro da animação da espada. A leitura dele: quando dizem que o golpe está fraco, desconfie primeiro da reação de quem apanha, e só depois do movimento de quem bate.

Ordem sugerida, porque nenhuma das quatro pede arte nova:

1. o inimigo pisca em branco;
2. o inimigo é empurrado para trás;
3. som de acerto;
4. pausa de impacto.

Rastro e faíscas ficam para depois. Duas conferências do relato:

- **Mudo e só som.** Rode a cena uma vez sem som e uma vez de olhos no som. Nas duas tem que dar para dizer que o golpe acertou.
- **Multidão.** Se num golpe em muitos inimigos eles somem da tela, baixe primeiro o tremor de câmera e o flash, antes de mexer no resto.

Fonte: https://x.com/nagi_aiwatch/status/2138255292215562636

## Três tamanhos de evento, com números de partida

O condz resume num artigo os números de uma skill aberta de game feel (não testado aqui). A ideia: separar os eventos do jogo em três tamanhos e dar a cada um uma faixa fixa, para o golpe crítico ficar maior que o golpe comum no jogo inteiro. O tremor vai de 0 a 1.

| Tamanho | Tremor | Pausa de impacto | Partículas | Exemplos |
|---|---|---|---|---|
| Pequeno | 0,1 a 0,2 | Nenhuma | 0 a 4 | Passo, moeda |
| Médio | 0,3 a 0,5 | 0,04 a 0,06 s | 6 a 12 | Golpe, pouso |
| Grande | 0,7 a 1 | 0,10 a 0,15 s | 20 a 40 | Crítico, chefe, explosão |

Ordem para acertar um evento, começando por um só (o golpe normal, por exemplo):

1. Jogue com os efeitos desligados e veja se o comando responde na hora. Se houver atraso, conserte antes: efeito não esconde atraso.
2. Ponha o som.
3. Ponha o clarão e a pausa.
4. Ponha o tremor por último, e fraco.
5. Jogue cinco minutos seguidos. O que cansar, diminua.

Peça um efeito por vez, com antes e depois de cada um.

Erros que a skill citada já avisa:

- **Tremer o personagem no lugar da câmera.** A mira e a colisão saem do lugar.
- **Pausa que não termina.** O relógio da pausa parou junto com o jogo. A pausa de impacto precisa de um relógio que não dependa do tempo do jogo.
- **Dois golpes seguidos.** O fim da primeira pausa corta a segunda.
- **Pausa acima de 0,15 s.** Parece travamento.
- **Efeito forte em passo e moeda.** Cansa e esconde os golpes.

Opções que não podem faltar: controle de tremor de 0 a 100%, opção de reduzir clarões (no máximo três clarões fortes por segundo) e golpe que dá para entender com o som desligado.

Tarefa de bom tamanho para um dia de agente: um efeito só visual, que não muda nada no combate. O exemplo do artigo é um rastro de dash diferente para cada classe.

O pacote de onde vêm esses números está em `14-modelos-e-ferramentas.md`. Fonte: https://x.com/condzxyz/status/2138294800382136345

## Doze truques, com ponto de partida e erro comum

O Artun (@boilerplatedev) publicou doze cartões de game feel, cada um com como montar, um número de partida e o erro mais comum (lidos os doze cartões; não testado aqui). A maior parte confirma o que este guia já diz. O que acrescenta está na tabela, agrupado pelo que cada truque mexe. Os tempos da pausa de impacto batem com a tabela de tamanhos acima: 3 a 6 quadros a 60 por segundo dão de 0,05 a 0,10 s.

| Truque | Ponto de partida | Erro comum |
|---|---|---|
| **Tempo** | | |
| Pausa de impacto | Congelar quem bate e quem apanha por 3 a 6 quadros, conforme o dano. Os comandos continuam sendo lidos durante a pausa | Pausar em todo evento pequeno |
| Antecipação | Golpe do inimigo com preparação de 0,3 a 0,8 s, pose ou clarão nítido, mais longa nos golpes fortes. Golpe do jogador com menos de 0,1 s de preparação | Preparação longa nos golpes do jogador: o controle parece lento |
| Coyote time | Pulo aceito por cerca de 0,1 s depois da borda. A tolerância acaba no pulo ou no pouso, e não aparece na tela | Janela longa demais: parece flutuar |
| Buffer de comando | Guardar o último comando por 0,10 a 0,15 s, executar no primeiro quadro livre e limpar depois de usar | Guardar por tempo demais: o comando velho dispara depois que o jogador mudou de ideia |
| **Forma e força** | | |
| Esticar e amassar | Esticar na direção do movimento, amassar por alguns quadros no pouso, largura vezes altura constante | Aplicar em parede e interface; só no que se move |
| Recuo do alvo | Direção vinda de quem bateu, força proporcional ao dano, e sempre depois da pausa: congela, depois lança | Jogar o jogador de um lado para o outro até ele perder o controle |
| Partículas de impacto | 8 a 15 partículas pequenas no ponto de contato (não no centro do inimigo), saindo na direção do golpe e sumindo em até 0,4 s | Partículas que escondem o inimigo: o efeito emoldura a ação, não cobre |
| **Tela e interface** | | |
| Tremor de câmera | Força e duração como parâmetros; forte por poucos quadros e encerrado em até meio segundo | Tremer o tempo todo |
| Câmera suave | Aproximar do alvo aos poucos, olhar à frente e ter zona morta (detalhes em `07-camera.md`) | Suavizar tanto que o jogador sai da tela |
| Números de dano | Surgem, sobem e somem em 0,6 s. Crítico maior, de outra cor e com um tremor curto. Acertos no mesmo alvo em até 0,2 s viram um número só | Cobrir a tela de números até ninguém ver a luta |
| Botões que reagem | Escala 0,92 ao apertar, 1,05 ao soltar e volta a 1 em 0,15 s, com um clique curto | Animação que atrasa o jogador: a resposta nunca bloqueia o comando |
| **Som** | | |
| Som em camadas | Três camadas juntas: estalo, corpo e grave (detalhes em `12-audio.md`) | Uma gravação só para tudo |

Cada cartão traz um prompt pronto para colar num agente. Não estão copiados aqui; escreva o seu a partir do brief do projeto. Fonte: https://x.com/boilerplatedev/status/2138417351036985623

## Quantos aparecem e quantos atacam

Relato de Harukjan, lido no pedido que ele publicou e no resumo do Nagi (não testado aqui; o jogo ainda não tem versão jogável pública). Ele montou em Unreal, em etapas com um agente, um campo de batalha com perto de 2.000 soldados contra um personagem só, e juntou as etapas num pedido único de cerca de 22.700 caracteres. O que serve para qualquer combate com muitos inimigos, inclusive com poucas dezenas, segundo o Nagi:

- **Dois números separados.** Quantos inimigos aparecem na tela é uma decisão; quantos podem golpear ao mesmo tempo é outra. No pedido dele, só dois ou três atacam por vez.
- **Quem espera tem trabalho.** Os outros ficam em guarda, andam de lado, fecham os vãos da fila e empurram por trás. Inimigo parado esperando a vez denuncia a fila.
- **O orçamento não se paga escondendo gente.** O pedido proíbe diminuir o exército visível para chegar a 60 fps. A economia vem de outro lugar: taxa de atualização mais baixa nos corpos distantes, trabalho compartilhado entre unidades e efeitos reaproveitados.
- **Um evento de contato só para movimento, som e efeito.** O mesmo contato do pé com o chão dispara os três, com resposta diferente por tipo de piso: torrão na lama, gotas e ondas na água, quase nada na pedra. É a mesma ideia do efeito preso à passada em `05-vfx.md`.

Como conferir: grave um minuto de combate e conte, quadro a quadro, quantos inimigos estão em animação de ataque; o número nunca passa do teto. Procure inimigo perto do jogador em pose neutra por mais de 2 segundos (limiar meu, de partida). Compare o número de inimigos visíveis antes e depois de otimizar: tem que ser o mesmo.

A fonte traz o pedido inteiro, escrito para um agente. Ele não está copiado aqui; leia na fonte e escreva o seu a partir do brief do projeto. Experimento 65. Fontes: https://x.com/Haruk9an/status/2138355644147151158 e https://x.com/nagi_aiwatch/status/2138612310260249012

## Tela que volta toda partida: curta e pulável

Relato de bnd, do roguelite de celular Perpetua (não testado aqui). A animação de vitória levava quase 9 segundos até aparecer o botão de continuar. Na primeira vitória ela emocionava; na décima, ele mesmo batia o dedo na tela para ver se andava mais rápido. Num roguelite essa tela volta a cada partida, então a equipe refez a animação em 5 segundos, com mais impacto, e um toque passou a pular direto para o resultado.

O que tiro daí para qualquer tela que se repete (vitória, derrota, recompensa, subida de nível):

- **Julgue a tela na décima vez, não na primeira.** A comemoração que agrada uma vez vira espera quando volta a cada partida.
- **Teto de duração e pulo desde o primeiro quadro.** Um toque leva ao resultado final, com a recompensa já entregue; pular nunca pode custar o prêmio.
- **Menos tempo, mais impacto.** O corte não é só acelerar: o momento forte vem antes e o resto sai.

Como conferir: cronometre do fim da partida até o botão de continuar e jogue dez partidas seguidas. Conte os toques dados na tela antes de o botão aparecer; toque repetido é o sinal de impaciência do relato. O teto de 5 segundos é o número dele, para um jogo de partidas curtas; trate como ponto de partida. A regra de pular sem deixar o jogo preso está em `08-cutscenes.md`. Experimento 67. Fonte: https://x.com/bndthescenes/status/2139127111633805707

## Dose

- **Gradue pela importância.** Pausa de impacto forte ao acertar a fraqueza do inimigo e quase nula contra resistência: o jogador sente a diferença sem ler número.
- **Pausa de impacto com parcimônia.** Guarde para os momentos de mais peso.
- **Ofereça desligar** tremor e flashes nas opções.

## Tolerância de entrada

- **Coyote time:** aceitar o pulo por alguns quadros (cerca de 5 a 10) depois de sair da borda.
- **Buffer de input:** guardar o comando dado um pouco antes de ele ser possível e executar assim que puder.
- O buffer vale para pulo, ataque, esquiva e menus.

Sem isso, o jogador sente que apertou na hora certa e o jogo negou.

## Molas no lugar de tween

Emendar dois tweens zera a velocidade na junção e aparece como tranco na câmera ou na UI. Uma mola-amortecedor acelera, assenta e pode passar do ponto, com rigidez e amortecimento ajustáveis. Use em câmera, UI e qualquer coisa que siga um alvo.

## Peso

- **Atraso dá peso.** Um barco parecia flutuar acima da água. A correção relatada: amostrar a altura das ondas em vários pontos sob o casco, ajustar um plano a eles para obter altura, inclinação e rolagem, e deixar o barco atrasar em relação às ondas.
- **Ação sobreposta.** Quando o personagem se abaixa, a cabeça lidera, a gola segue e o cabo continua balançando. Partes diferentes param em tempos diferentes.
- **Escala com massa.** Ao mudar o tamanho de um objeto físico, mude a massa com o volume e mantenha-o apoiado na superfície.

### O peso de um tiro está no custo de quem atira

Relato do Nagi sobre o jogo em desenvolvimento Caligo Tempestas, um robô com canhão que roda no navegador (não testado aqui; números do relato): explosão maior não dá peso. O peso aparece no que o disparo cobra de quem dispara. Cinco peças, nesta ordem:

1. **Recuo no corpo inteiro.** Um impulso único no ponto de fixação da arma, contra a direção do tiro, que passa para tronco, quadril e pernas com um pequeno atraso em cada um; a carga nas costas balança por último. Sem isso, as outras quatro não salvam.
2. **Postura muda o recuo.** Três estados (andando, parado, firmado no chão) com multiplicadores diferentes. O relato sugere começar em 1,0, 0,6 e 0,3 e deixar o tombo só para o tiro andando. No vídeo do autor do jogo, o corpo balança cerca de 1,6 s em pé e 0,8 s firmado.
3. **Luz do disparo.** Uma luz pontual na boca do canhão que ilumina o chão e o próprio robô, sobe em uns dois quadros e some em até 0,15 s. Chama sem luz parece adesivo.
4. **Efeito de contato separado.** A poeira ou neve do disparo e a do corpo batendo no chão são dois efeitos, cada um no seu instante e no seu ponto de contato.
5. **Tempo de recuperação.** Levantar em etapas, sem aceitar movimento nem novo disparo até os dois pés tocarem o chão. O vídeo usa cerca de 7,5 s; para jogo controlado pelo jogador, o relato sugere começar em 3 s.

Como conferir: mesma cena, mesma câmera, um disparo, uma peça alterada por vez, gravando antes e depois. Compare sem som. No fim, esconda chama e fumaça: o tiro ainda tem que parecer pesado e a direção dele tem que ser legível. Confira também se a taxa de quadros não caiu.

A fonte traz cinco prompts prontos para colar num agente. Não estão copiados aqui; leia na fonte e escreva o seu a partir do brief do projeto. Fonte: https://x.com/nagi_aiwatch/status/2138150999043026946

## Conferência

- Cada camada melhora a leitura do golpe em teste com jogador?
- Dá para jogar dez minutos sem cansar?
- O comando apertado "quase na hora" é aceito?
- Algum movimento de câmera ou UI dá tranco na emenda?
- O acerto é legível sem som e também só pelo som?
- Com chama e fumaça escondidas, o disparo ainda parece pesado?
- O tremor está na câmera, e não no personagem?
- A pausa de impacto termina mesmo com o jogo pausado, e dois golpes seguidos não cortam a pausa um do outro?
- Crítico, golpe comum e passo ficam em tamanhos claramente diferentes?
- Com muitos inimigos, só dois ou três atacam por vez e os outros se mexem com propósito?
- O comando apertado durante a pausa de impacto sai no primeiro quadro livre?
- Numa luta com muitos acertos, os números de dano deixam o inimigo visível?
- Algum botão ou efeito de interface atrasa um clique rápido?
- Uma tela que volta a cada partida mostra o botão de continuar em poucos segundos e pode ser pulada com um toque, sem perder a recompensa?
