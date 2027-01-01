# Sprites, pixel art e 2D

Modelo de imagem acerta a aparência e erra o movimento; modelo de vídeo acerta o movimento. Quem tenta folhas de sprite direto por imagem esbarra em pernas de caminhada que nunca saem certas. Fontes: LayrKits, Kevin Ngo (vídeo com legenda), Kimo, Chong-U, Cayden, Startracker, CuteGuy (sobre o Dotomata).

## Três defeitos de sprite gerado

- **Pixels falsos ("mixels"):** pixels de tamanhos diferentes, fora de uma grade única.
- **Quadros que vazam** um no outro na folha.
- **Quadros que derivam** de posição, fazendo o personagem tremer.

Os três se resolvem por script, não por prompt.

## Do vídeo à folha de sprites

1. **Primeiro quadro seguro** (ver `04-animacao.md`): verde chapado, corpo inteiro, bordas livres.
2. **Vídeo com câmera travada**, personagem no lugar.
3. **Extrair os quadros em resolução cheia** com ffmpeg, sem recortar em volta do personagem. O quadro inteiro faz parte do alinhamento; recortar muda a escala e cria movimento falso de câmera.
4. **Folha de contato numerada** e escolha dos quadros olhando para ela.
5. **Ordem de escolha:** primeiro o quadro 1 (a pose jogável de início), depois o último (recuperação limpa), e só então os tempos do meio: antecipação, contato, continuação, recuperação. Amostrar por igual costuma começar a folha num ponto estranho.
6. **Versões de 12 e de 24 quadros.** A de 12 costuma ser o asset do jogo.
7. **Remover o verde, montar a folha e revisar** antes de copiar para o jogo.

Se a animação parecer presa no loop, os últimos quadros estão parecidos demais com os primeiros: mantenha só o que melhor emenda. Chroma key sai de graça; remoção de fundo por IA custa.

## Pivô nas solas, não no centro

Relato de Silen, com um teste desenhado para isso (não testado aqui): duas poses do mesmo personagem, em pé e agachado, com os mesmos desenhos. O quadro agachado é 16 pixels mais baixo. Com o pivô no centro de cada quadro, a engine alinha os centros, e as botas do agachado sobem 8 pixels: o personagem flutua ao agachar. Com o pivô na linha das solas, os pés ficam no chão nas duas poses.

Regra: em personagem que pisa no chão, o pivô de todo quadro fica na linha das solas, no meio dos pés, e o script que monta a folha grava esse ponto por quadro. Vale para qualquer troca entre poses de alturas diferentes (agachar, pular, cair, atacar com a arma erguida). Para conferir, meça a linha mais baixa de pixels opacos de cada quadro já posicionado pelo pivô: ela deve ser a mesma em todas as poses apoiadas no chão. Fonte: https://x.com/silenbuilds/status/2137561787490857348

## Uma pose, um rig 2D e passos de pixel inteiro

Relato de CuteGuy sobre o Dotomata, projeto aberto de zeikar (não testado aqui; o repositório não foi lido). É a versão com método da rota "sprites animados com rig" citada em "Outras rotas": o modelo de imagem desenha uma pose só, e o movimento vem de um rig 2D que desloca as partes em passos de pixel inteiro, então não nasce pixel novo nem cor nova entre os quadros.

1. **Uma pose de base:** personagem de lado, virado para a direita, em pé. Aprovar antes de seguir.
2. **Reduzir à grade e à paleta do jogo,** e só então separar as partes (cabeça, tronco, membros, equipamento), gravando a posição de cada junta.
3. **Modelos de movimento reaproveitáveis:** parado, ataque, dano e queda; conforme o personagem, guarda, piscar, andar e correr. Personagens novos usam os mesmos modelos, e por isso o tempo do ataque fica igual entre variantes (um guarda com outro capacete e outro escudo).
4. **Conferências automáticas:** linha dos pés que muda de altura, cor fora da paleta, pixel semitransparente e desenho encostando na borda do quadro.
5. **O que sai:** folha PNG transparente, máscara de silhueta (para o clarão de dano) e um JSON de movimento com posição e tempo por quadro. Como a pose aprovada e os modelos ficam no controle de versão, a folha pode ser refeita a partir das fontes.

Limite previsível: o rig move partes rígidas. Serve a personagem pequeno e de lado; giro de tronco, capa e cabelo solto pedem quadros desenhados ou a rota por vídeo. O projeto traz plugins e uma ferramenta de linha de comando; veja o repositório indicado na fonte e leia a licença antes de instalar. Experimento 55. Fonte: https://x.com/cutetoxicguy/status/2138273910810636387

## Limpeza de pixel art

1. Achar a grade pretendida.
2. Reconstruir com uma cor por célula.
3. Remover o fundo com corte seco.
4. Fechar as falhas que isso deixa no contorno.
5. Travar na paleta do jogo.
6. Só então animar, a partir desse quadro limpo.

Em vídeo, monte a paleta a partir de vários quadros de uma vez e compartilhe entre eles, para as cores não piscarem. Autores preferem modelos baseados no Nano Banana ao GPT Image para pixel art.

## Um pipeline completo de pixel art (Starglade)

- **Chave de estilo:** uma pintura inicial vai como referência em quase todo pedido.
- **Pintar grande, depois encaixar na grade,** uma cor por célula, de uma paleta única. Um script faz isso assim que a imagem volta; em animações, encaixa a tira inteira, separa, alinha e confere os quadros.
- **Mapa a partir de uma planta chapada:** cada cor da planta representa uma superfície. O modelo pinta por cima, pedaço por pedaço, com os vizinhos já prontos colados, para as emendas ficarem contínuas.
- **Animação de objeto:** copiar o quadro pronto dez vezes, descrever cada quadro numa frase, e um pedido devolve a sequência.
- **Personagens:** centenas de quadros em oito direções a partir de uma folha de design aprovada. Cada quadro de corrida começa como uma pose rascunhada, e o modelo pinta o personagem por cima.
- **Normal map por sprite,** para a luz da engine reagir.
- **Som a partir de imagem:** ver `12-audio.md`.

## Alfa limpo para sprites com efeitos

Em sprites carregados de VFX, o recorte comum deixa grão ou deslocamento. Solução relatada: gerar a animação, obter o alfa sólido do personagem com um modelo de segmentação (BiRefNet), calcular um alfa por luminância e usar como alfa final o maior dos dois. Roda em GPU local ou num notebook em nuvem. Para estilo anime 2D, 12 fps costuma bastar.

## Cena isométrica em pixel art

Pedir "um café isométrico" num prompt só dá quatro problemas: pixels borrados, perspectiva e escala tortas, imagem sem dados de jogo (sem grade de navegação nem oclusão) e borrão a cada reedição. A saída é separar estrutura de pintura:

- **Caixa cinza 3D trava a estrutura.** Um blockout ortográfico fixa perspectiva, proporção e escala; o modelo de imagem cuida só de pixel, material e luz. Exporte junto: placa limpa (sem móveis), blocagem de cor, máscaras por prop, camada de primeiro plano, mapa de profundidade com grade de navegação e checagem de escala do personagem.
- **Ladrilho piloto.** Pinte um único ladrilho central, aprove pincelada, paleta e contorno, e só então expanda.
- **Expansão em dominó.** Ladrilhos sobrepostos a partir do piloto, sempre com ele como referência, e um passo que apaga emendas retas.
- **Placa limpa somente leitura.** O cenário vazio fica congelado; cada móvel é uma camada com alfa binário, trocada sem repintar o chão. Reenviar a imagem inteira para trocar um móvel borra tudo em duas edições.

A ideia serve também ao 3D: geometria e escala vêm de código, e o modelo de imagem só pinta por cima.

## Pixel art em 3D sem piscar

Relato do Nagi, que reuniu 14 ferramentas abertas para pixel art com volume e rodou algumas (não testado aqui; números do relato). O defeito típico de uma cena 3D desenhada em baixa resolução é a borda e a sombra piscarem quando a câmera anda. A correção que ele mediu numa das ferramentas para Godot: alinhar a câmera à grade, andando um pixel de cada vez. Numa cena parada com a câmera indo para o lado, os pixels que piscavam caíram de 5,9% para 0,45%. Vale só para câmera sem perspectiva, e girar a câmera pede novo alinhamento.

Como julgar: nunca pela imagem parada. Mova a câmera de lado e olhe bordas e sombras.

Por onde começar, segundo o relato:

| Quero | Rota | Limite relatado |
|---|---|---|
| Ver se o estilo combina com um modelo 3D que já tenho | ink-studio, que converte um modelo em pixel art com volume | A cor da textura some; fica só a cor do material |
| A tela inteira em pixel art no Godot | godot-3d-pixel-art (câmera na grade) e um shader de contorno de um pixel | Só câmera ortográfica |
| A tela inteira em pixel art no Unity | unity-isometric-pixel-pipeline ou PixelPipeline | O primeiro não combina com material realista; o segundo não é para celular |
| Quadros 2D a partir de um modelo 3D animado | GodotPixelRenderer | A luz fica fixa no momento da exportação |
| Quadros 2D em oito direções sem ter modelo | spritekiln, que descreve ossos e formas num arquivo de configuração | Não lê modelo 3D pronto |
| Arrumar pixel art torta gerada por IA | spritefusion-pixel-snapper, que acerta a grade e reduz as cores | Só 2D |

Ele avisa que o código é aberto, mas os assets de exemplo têm direitos próprios: não os ponha no seu jogo. Os endereços estão na fonte; leia cada repositório e a licença antes de instalar. Fonte: https://x.com/nagi_aiwatch/status/2138179147407257761

## Movimento por código para sprite parado

Relato de Ned Eulers, do jogo de pesca Deepwater Ledger (não testado aqui). O aquário tinha 132 espécies e só 23 com ciclo de nado de quatro quadros. Em vez de desenhar uma folha para cada uma das outras 109, a equipe animou a arte parada com código do jogo, em tempo de execução: ondas pequenas pelo corpo e pela cauda nos peixes, asas que flexionam nas raias, movimento perto da parte de baixo do corpo em outros bichos. Ostras e mexilhões ficam presos no lugar, bichos de fundo andam devagar, e os nadadores grandes deslizam em vez de disparar como peixinho.

Os defeitos que apareceram e como foram tratados:

- **Peixe nadando de ré.** Vários sprites originais olhavam para a esquerda e o código de movimento supunha a direita. Eles corrigiram o lado de origem de cada sprite, fizeram o peixe visto de lado terminar a virada antes de seguir no sentido oposto, e giraram os bichos vistos de cima para o rumo em que andam.
- **Tubarão que inverte depressa ou trava na borda.** Com o tanque cheio, mudaram a forma de o tubarão se comprometer com a virada, limitaram o balanço de desvio e deixaram a batida da cauda mais lenta nos maiores.
- **Tamanho que se lê.** Uma escala comprimida deixa o tubarão-baleia bem maior que um peixinho sem ocupar o tanque inteiro.

Os números do relato: o primeiro teste rodou 79.200 conferências de direção sem movimento de ré. Na sessão revisada, 72.411 conferências, nenhum deslocamento de ré, nenhuma inversão rápida de tubarão (tinha havido uma) e a maior quase-parada em cerca de 0,12 s, contra 0,70 s antes. Ele avisa que a disposição dos peixes era sorteada, então não é uma medição controlada, e que a equipe também assistiu às gravações: direção certa não prova que o movimento ficou natural.

Como conferir: guarde por sprite o lado para onde a arte olha. A cada quadro, compare o sentido do deslocamento com o lado para onde o sprite aponta e conte os quadros de ré; conte as inversões seguidas em pouco tempo e o maior intervalo quase parado. Guarde a versão anterior para comparar. Experimento 69. Fonte: https://x.com/nedeulers/status/2139017718686789639

## Outras rotas

- **Sprites desenhados pelo agente:** partes do corpo criadas em separado e animadas com rig, sem modelo de imagem. Relato promocional; teste antes de confiar.
- **Herói 2D em mundo 3D:** sprite de personagem (correr, pular, atacar) dentro de um cenário 3D.
- **Só modelo de imagem, para economizar:** grade de referência com o número de quadros, prompt de folha escrito para modelo de imagem, e os mesmos scripts de extração e limpeza. Mais frustrante, mas possível.

## Quando quebra

| Sintoma | Causa provável | Correção |
|---|---|---|
| Personagem treme no lugar | Quadros derivam ou foram recortados | Não recortar; ancorar e normalizar por script |
| Personagem sobe ou afunda ao agachar ou trocar de pose | Pivô no centro do quadro, e os quadros têm alturas diferentes | Pivô na linha das solas, gravado por quadro |
| Cor nova ou pixel meio transparente aparece entre quadros da animação | Partes giradas ou movidas em fração de pixel | Mover as partes em passos de pixel inteiro e conferir paleta e alfa por script |
| Pixels de tamanhos diferentes | Imagem gerada fora de grade | Achar a grade e reconstruir |
| Cores piscam entre quadros | Paleta por quadro | Paleta compartilhada entre quadros |
| Loop parece preso | Fim parecido demais com o começo | Cortar os últimos quadros |
| Halo verde ou grão na borda | Chroma em sprite com efeitos | Alfa combinado (segmentação e luminância) |
| Borda e sombra piscam quando a câmera anda numa cena 3D em pixel art | Câmera fora da grade de pixels | Câmera ortográfica alinhada à grade, um pixel por vez |
| Paredes tortas na cena isométrica | Estrutura deixada para o modelo de imagem | Caixa cinza ortográfica como base |
| Chão borra ao trocar um móvel | Reenvio da imagem inteira | Placa limpa e camadas por móvel |
| Sprite anda de ré | A arte olha para um lado e o código supõe o outro | Gravar o lado de origem por sprite e terminar a virada antes de seguir no sentido oposto |
