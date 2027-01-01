# Experimentos

Cada linha é uma técnica do estudo transformada em teste, com critério objetivo. Só entra em regra de projeto ou em material de ensino o que foi aprovado. Registre cada execução com `assets/modelos/EXPERIMENTO.md`, incluindo o custo real.

Status possíveis: A testar, Testando, Aprovado, Reprovado. Todos começam em "A testar".

## Modelo e rig

| # | Teste | Passa se | Status |
|---|---|---|---|
| 1 | Folha ortográfica, mãos vazias, vistas nos encaixes certos | Sem segundo rosto e sem adereço fundido | A testar |
| 2 | Limpeza, decimação e bake de cor e normal | Orçamento de triângulos atingido sem perda visível lado a lado | A testar |
| 3 | Pesos por regra e teste de poses | Aresta mais esticada cai e não há espinhos | A testar |
| 4 | Prop por código com lista de números | Vão zero entre peças e medidas iguais à lista | A testar |
| 34 | Personagem gerado: remalha e bake do gerador contra decimação e bake no Blender, com o equipamento já nas referências | No orçamento de triângulos, o rosto e o detalhe de superfície ficam iguais ou melhores lado a lado na câmera do jogo, sem editar a malha | A testar |
| 35 | Prop por código com peças que giram: origem no eixo e varredura de folga em passos de 5 graus | Zero sobreposições fora da zona do eixo numa volta inteira de cada peça móvel | A testar |
| 46 | Esfera maciça apertada entre duas placas até metade da altura, com e sem correção de volume | Durante o aperto o volume fica em 90% ou mais e a largura é claramente maior que na versão sem correção, sem atravessar a placa; dois segundos depois de solta, a altura volta a 95% a 105% | A testar |
| 53 | Cabeça gerada à parte, de vistas em close, contra o personagem inteiro numa geração só | A sobreposição da silhueta de frente com a da arte (interseção sobre união das máscaras) sobe pelo menos 10 pontos, o rosto fica no estilo da arte e a emenda do pescoço não aparece na câmera do jogo | A testar |
| 54 | Refino de um modelo gerado em rodadas, com revisor separado, nota alvo de 90 e parada na nona rodada | A nota chega a 90 em até 9 rodadas e, num lado a lado às cegas na câmera do jogo, a pessoa escolhe o modelo refinado; tempo e custo anotados | A testar |

## Animação

| # | Teste | Passa se | Status |
|---|---|---|---|
| 5 | Animação por vídeo de referência, corrigida lado a lado | Sem estalo, loop aberto ou pé deslizando nas métricas | A testar |
| 6 | Primeiro quadro seguro | Nada sai do quadro em nenhum frame | A testar |
| 7 | A/B com e sem esqueleto pintado | Menos rodadas de correção até passar no teste 5 | A testar |
| 8 | Mesmo movimento em vários modelos de vídeo | Melhor resultado no teste 5 pelo menor custo | A testar |
| 9 | Clipes por código com limites de junta e IK nos pés | Números da verificação dentro do limite definido | A testar |
| 10 | Prompt de vídeo com câmera e posição travadas | Personagem não anda nem gira no quadro | A testar |
| 31 | Camada de dedos do Handcraft num personagem com arma ou ferramenta na mão | Nenhum dedo atravessa o cabo nos quadros amostrados e a animação do braço não muda | A testar |
| 32 | Fluxo por vídeo ponta a ponta numa caminhada: modelo, imagem com esqueleto, vídeo, agente | Passa nas três conferências (pé, salto de osso, partes se atravessando) em 8 quadros de lado e de frente; custo real perto do relatado | A testar |
| 33 | Vídeo de celular de uma pessoa andando de lado como referência | Passa no teste 5 sem custo de vídeo | A testar |
| 68 | Meia-volta no meio do passo, em piso plano e em escada, com o alvo do pé no ar refeito na virada | Na mesma entrada gravada antes e depois, a maior separação lateral dos tornozelos cai e fica abaixo de 30 cm (limiar meu, de partida), a sola não atravessa o degrau em nenhum passo da simulação, e de dois ângulos quadril e joelhos não torcem | A testar |

## VFX e game feel

| # | Teste | Passa se | Status |
|---|---|---|---|
| 11 | VFX: keyframes, vídeo, shader em tempo real | Lado a lado aprovado e custo de quadro no orçamento | A testar |
| 12 | Hierarquia de VFX | Em tons de cinza, o pico de brilho está no impacto | A testar |
| 13 | Timing em três estágios, pico no primeiro quarto | Golpe lê melhor que com curva linear, em teste com jogador | A testar |
| 14 | Camadas de game feel, uma por vez | Cada camada melhora a leitura do golpe | A testar |
| 44 | Reação do alvo primeiro (pisca em branco, recuo, som, pausa de impacto), sem tocar na animação do ataque | Quem assiste diz que o golpe acertou tanto no vídeo sem som quanto só pelo som; num golpe em vários inimigos, todos continuam visíveis | A testar |
| 45 | Peso do disparo pelo custo de quem atira: recuo no corpo, três posturas, luz do disparo, contato separado, recuperação | Com chama e fumaça escondidas e sem som, dá para dizer a direção do tiro e distinguir as três posturas lado a lado; a taxa de quadros não cai | A testar |
| 49 | Três tamanhos de evento com as faixas de partida (tremor, pausa, partículas) | Quem joga aponta o crítico como maior que o golpe comum, e ninguém reclama de cansaço em cinco minutos seguidos | A testar |
| 50 | Pausa de impacto com relógio próprio: dois golpes seguidos e pausa do jogo no meio | Toda pausa termina, nenhuma passa de 0,15 s e a segunda não é cortada pela primeira | A testar |
| 52 | Efeito tirado de vídeo gerado: quadros isolados numa folha transparente e tempo ajustado na engine | Sobre fundo claro e sobre fundo escuro não sobra fundo nem personagem na folha; antecipação, impacto e dissipação mudam de duração na engine sem gerar vídeo novo; o quadro pausado no impacto lê sozinho | A testar |
| 57 | Pausa de impacto que não para a leitura dos comandos | O comando apertado durante a pausa sai no primeiro quadro livre em vinte de vinte tentativas | A testar |
| 58 | Números de dano com fusão de acertos em 0,2 s e crítico destacado | Numa luta com muitos acertos o inimigo continua visível, e o crítico é reconhecido sem ler o valor | A testar |
| 59 | Antecipação do inimigo de 0,3 a 0,8 s, maior nos golpes fortes, com golpe do jogador abaixo de 0,1 s | Jogador novo desvia do golpe forte até a segunda tentativa e não acha o próprio ataque lento | A testar |
| 60 | Som de golpe em três camadas, com a música cedendo no golpe grande | Em teste cego o golpe em camadas é apontado como mais pesado, e a música volta sem tranco | A testar |
| 61 | Botões que reagem (0,92 ao apertar, 1,05 ao soltar, 0,15 s) sem bloquear o comando | Nenhum clique rápido é perdido, e quem usa descreve o menu como mais responsivo | A testar |
| 62 | Respingo de passada com quadros reaproveitados do efeito de ataque, preso ao contato do pé, com onda em parábola de 200 ms e 8 gotas | Pausando em cada contato, o respingo nasce nesse quadro e sob o pé certo; com a corrida 50% mais rápida ele continua casado com a passada; nenhum resto de respingo fica na tela 0,5 s depois do contato | A testar |
| 65 | Teto de dois ou três atacantes ao mesmo tempo, separado do número de inimigos na tela, com tarefa para quem espera | Em um minuto de gravação com 20 ou mais inimigos, nenhum quadro tem mais atacantes que o teto; nenhum inimigo perto do jogador fica mais de 2 s em pose neutra; quem joga diz que se sentiu cercado, e não numa fila; o número de inimigos visíveis é o mesmo antes e depois de otimizar | A testar |
| 67 | Tela de vitória com teto de 5 s e pulo com um toque, contra a versão longa | Em dez partidas seguidas, o botão de continuar aparece em até 5 s, um toque leva ao resultado sem perder a recompensa, e ninguém toca na tela mais de uma vez para apressar | A testar |

## Render e cena

| # | Teste | Passa se | Status |
|---|---|---|---|
| 15 | Cena por nota contra a referência, LUT no fim | Nota sobe e estabiliza | A testar |
| 16 | Luz por termos técnicos, com antes e depois | Leitura do personagem melhora em tons de cinza | A testar |
| 17 | Painel de controles ao vivo com presets | Ajuste sai sem novo pedido | A testar |
| 18 | Passe de visual separado do gameplay | Aproxima da imagem de clima sem perder o orçamento de quadro | A testar |
| 19 | Encaixe por raycast depois da decoração | Nenhum item fica acima da superfície | A testar |
| 36 | GLB de navegador com texturas KTX2 (ETC1S na cor, UASTC no normal map) e geometria comprimida por último | Memória de textura na GPU cai pelo menos pela metade, medida na engine, sem diferença visível lado a lado nem blocos no normal map | A testar |
| 56 | Campo de grama 2D por instâncias, com quatro números por lâmina (amplitude, velocidade, variante, cor), e nuvem sombreada pela inclinação do ruído | 6.000 lâminas com balanço a 60 fps na máquina alvo, sem cor fora da paleta; a face clara da nuvem acompanha a direção do sol quando ela muda | A testar |
| 63 | Cenário montado só com assets escaneados em qualidade média, em quatro capturas da mesma câmera fixa (caixa, paredes, chão com emenda, vegetação) | Na última captura não aparece caixa cinza, verso oco nem rocha flutuando; a cena inteira fica dentro do orçamento de triângulos do projeto; trocar pela qualidade alta só o asset do primeiro plano não derruba a taxa de quadros | A testar |
| 64 | Render de um prop em etapas com a câmera travada: prova do cinza antes dos materiais, números de partida de material e uma luz por vez, contra o mesmo prop num pedido só | Num lado a lado às cegas da mesma câmera, a pessoa escolhe a versão em etapas; a captura em cinza já lê a forma; cada etapa tem a sua captura e nenhuma rodada mudou duas coisas | A testar |
| 70 | Mancha molhada com uma máscara só por cima de peças com textura própria, lida em coordenadas de mundo no objeto fixo e locais no objeto móvel | O círculo de teste cruza três tábuas sem degrau nas emendas; ao mover o objeto móvel, a mancha vai junto; com a luz andando, a área molhada fica mais escura e brilha diferente da seca | A testar |

## 2D

| # | Teste | Passa se | Status |
|---|---|---|---|
| 20 | Sprites: grade, paleta única e normal map | Uma cor por célula e a luz da engine reage | A testar |
| 21 | Seleção de quadros: primeiro, último, meio | O loop não parece preso | A testar |
| 22 | Mapa pintado sobre planta chapada, com vizinhos colados | Emendas contínuas entre os pedaços | A testar |
| 23 | Caixa cinza ortográfica como base de cena pintada | Paredes e escala não entortam | A testar |
| 24 | Alfa combinado em sprite com efeitos | Sem halo nem grão sob luz dinâmica | A testar |
| 37 | Pivô na linha das solas em poses de alturas diferentes (em pé e agachado) | A linha mais baixa de pixels opacos fica na mesma altura da tela nas duas poses | A testar |
| 47 | Cena 3D em pixel art com a câmera ortográfica alinhada à grade, contra a mesma cena sem alinhar | Numa gravação com a câmera andando de lado sobre a cena parada, a fração de pixels que piscam cai pelo menos pela metade e bordas e sombras não tremem a olho | A testar |
| 55 | Folha de sprites a partir de uma pose, com rig 2D em passos de pixel inteiro e modelos de movimento compartilhados | Em todos os quadros: mesma linha dos pés nas poses apoiadas, zero cor fora da paleta, zero pixel semitransparente, nada encosta na borda; um segundo personagem usa os mesmos modelos com o mesmo tempo de ataque | A testar |
| 66 | Skill aberta de pixel art (Wet Pixels) num personagem de quatro direções, contra o fluxo atual do guia 11 | A skill foi lida antes de instalar; as conferências do guia 11 (linha dos pés, zero cor fora da paleta, zero pixel semitransparente, contorno estável entre quadros) passam sem correção manual, em menos rodadas que o fluxo atual | A testar |
| 69 | Sprites parados animados por código (onda no corpo e na cauda), com o lado de origem gravado por sprite e a virada terminando antes de seguir | Em um minuto gravado com dez ou mais sprites: zero quadro de movimento de ré, zero inversão em menos de 0,5 s e nenhuma quase-parada acima de 0,2 s (limiares meus, de partida); o maior bicho bate a cauda mais devagar que o menor | A testar |

## Processo, câmera, cutscene e áudio

| # | Teste | Passa se | Status |
|---|---|---|---|
| 25 | Brief por sistema com cabeçalho fixo e registro de progresso | Nenhuma sessão estoura o limite; o que funcionava continua | A testar |
| 26 | JSON de prompts aprovados e log de shaders | Asset novo não destoa dos antigos | A testar |
| 27 | UI: gerar a imagem da tela e mandar o agente igualar | Lado a lado aprovado | A testar |
| 28 | Cutscene com camera blend e animação de skip | Entra e sai sem tranco; pular restaura o gameplay | A testar |
| 29 | Câmera com distância e FOV derivados do pitch | Sem salto ao olhar para cima ou para baixo | A testar |
| 30 | Som a partir de espectrograma pintado | Som reconhecível depois da conversão | A testar |
| 38 | Mesma tarefa em dois modelos, por tipo de tarefa (código, UI, efeito, animação) | Um deles passa no critério da tarefa em menos tempo ou custo, sem mais rodadas de correção; a divisão fica escrita no projeto | A testar |
| 39 | Retopologia automática no Blender (CurioMesh) num asset orgânico pesado | Contagem de faces cai pelo menos 90%, sem diferença visível lado a lado e sem face quebrada | A testar |
| 40 | Agente ligado ao editor por MCP (Godot MCP) num erro de execução real | O agente lê o erro e corrige sem ninguém copiar log nem captura | A testar |
| 41 | Playwright dirigindo a versão de navegador do jogo | Um roteiro de dois minutos roda sozinho, com capturas e sem erro no console | A testar |
| 42 | Rig por IA aberto (UniRig) contra o rig automático pago, no mesmo personagem | Aresta mais esticada no teste de poses igual ou menor, com custo menor | A testar |
| 43 | Ossos e clipes prontos pelo navegador (Mesh2Motion) como primeira animação de um personagem novo | Passa nas métricas de animação (pé, loop, salto de osso) sem edição manual | A testar |
| 48 | Teste de três partes (estado antes, comando, estado depois, reinício) rodado pelo agente em três tamanhos de tela, mais um botão de bug | O teste falha quando o bug é posto de volta de propósito; nenhum botão cobre o personagem nem há texto cortado nas três telas; um relato com uma ordem embutida não muda o que o agente faz | A testar |
| 51 | Áudio no navegador: primeiro som depois de um clique e depois de trocar de aba, com variação de tom e volume no passo | O som toca nas duas situações, e em vinte passos seguidos ninguém percebe repetição | A testar |
| 71 | Som gerado pensando no corte: 1 s de silêncio entre dois sons, posição do microfone no pedido, respiração em arquivo separado, vento cedendo 0,5 s em volta do trovão | A chuva recortada fecha o loop sem estalo; a respiração para sozinha sem cortar vento nem chuva; de olhos fechados, quem ouve diz o que aconteceu e prefere a versão com o vento cedendo | A testar |

## Ordem sugerida

Modelo e rig (1 a 4, 34, 35, 46, 53 e 54), animação (5 a 10, 31 a 33 e 68), render (15 a 19, 36, 56, 63, 64 e 70), VFX e game feel (11 a 14, 44, 45, 49, 50, 52, 57 a 62, 65 e 67), e o restante conforme o jogo pedir.
