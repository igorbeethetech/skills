# Luz e renderização

O ganho mais barato em render é pedir a técnica pelo nome e comparar antes e depois. Fontes: Mike Yan, Kevin Ngo, rewind, Chetan Ankola, Kensei, Gogna, Yolwoocle, Andrew (Bob), Nagi, artigos sobre Tunic, Hades e Diablo IV (trechos).

## Vocabulário

| Termo | O que faz |
|---|---|
| Luz ou névoa volumétrica | O ar pega a luz; raios visíveis que somem na névoa |
| Oclusão de ambiente (AO) | Escurece de leve cantos e frestas onde a luz chega mal |
| PBR (roughness, metallic, normal) | Materiais reagem à luz; imperfeições sutis de superfície |
| Perspectiva atmosférica | Menos contraste e saturação ao longe, com leve névoa |
| Rim lighting | Contorno de luz que destaca o personagem do fundo |
| Reflexos planares | Reflexo em tempo real na água, distorcido pelas ondas |
| Reflection probes | Reflexos assados de pontos da cena, baratos |
| Profundidade de campo | Um plano nítido, o resto suave |
| Tone mapping (ACES) | Converte a luz da cena para a faixa da tela com contraste de filme |
| Bloom | Halo em torno do que é muito claro |
| Color grading / LUT | Último passo: desloca as cores da imagem final para dar o clima |

Antes de escrever o pedido, vale abrir outra conversa só para discutir como um profissional melhoraria a cena e aprender os termos. Depois, peça um controle deslizante de antes e depois para inspecionar o efeito.

## Nota contra a referência

1. Escolha uma imagem como alvo do visual.
2. Renderize da câmera do jogo.
3. Rode `scripts/score_render.py` para comparar cor, luz, contraste e detalhe (0 a 100).
4. Corrija primeiro a cena: luz, névoa, layout.
5. Só no fim ajuste o color grading (LUT) à referência.
6. Repita: render, nota, lado a lado, uma mudança.

A nota diz se a mudança aproximou do alvo. Uma nota alta com imagem feia existe; olhe sempre o lado a lado.

## Passe de visual separado do gameplay

Uma primeira build costuma sair chapada e cinza. Faça um brief só de visual, contra a imagem de clima, sem tocar em gameplay. Itens que um autor pediu de uma vez: profundidade de campo, reflection probes assados, um material de destaque, luz-chave fria com contraluz no herói, AO, e um volume global com tone mapping, bloom e grão. O brief termina com par de antes e depois do mesmo ponto e FPS antes e depois.

## Render em etapas, com a prova do cinza

Relato de Andrew (@bndrw88), autor do Bob, um programa de 3D operado por agentes (não testado aqui). O artigo é um tutorial da ferramenta dele, mas a ordem serve para qualquer render ou prop feito por agente, no Blender inclusive. A ideia central: cada etapa tem a sua prévia, e a câmera fica travada desde cedo para as versões serem comparáveis.

1. **Clima e números antes da forma.** Escolha o clima em poucas palavras (luz de janela e madeira; fundo escuro com uma luz suave; rua molhada com neon). Se houver foto de referência, peça primeiro as proporções escritas em números e construa a partir delas.
2. **Formas simples em tamanho real, e a câmera.** Sem detalhe nem material. Quando o enquadramento agradar, trave a câmera.
3. **Malha e detalhe.** Parte redonda que saiu facetada ganha subdivisão, parte plana perde faces, sobreposições saem. Depois, arestas levemente arredondadas, frestas, parafusos e emendas, com cada peça nomeada. Aresta perfeitamente viva é o que mais dá cara de barato, diz ele.
4. **A prova do cinza.** Um render em cinza chapado, com uma luz suave só. Se a forma não agrada em cinza, material nenhum resolve; volte à etapa anterior.
5. **Materiais com números de partida.** Roughness perto de 0,05 é espelho, 0,3 é acetinado e 0,8 é fosco. Metallic é 1 só para metal nu e 0 para todo o resto, tinta incluída. Cor base sem preto puro, sem branco puro e sem sombra pintada. Índice de refração: 1,33 para água, 1,5 para vidro, 2,4 para diamante, sempre com alguma coisa atrás do vidro. Relevo falso em dose baixa; emissão demais estoura em branco.
6. **Uma luz por vez.** Principal grande e suave, de lado; preenchimento fraco do outro lado; contraluz para recortar o objeto. Principal forte com preenchimento fraco dá drama; luz parelha dá calma. Ajuste a exposição da câmera antes de mexer na força das luzes.
7. **Prévia antes do final.** Confira bordas, luz principal, sombras, materiais e avisos numa prévia rápida, e só então peça a versão final.

Correções que ele lista, sempre uma mudança por vez e dizendo o que deve ficar igual:

| Sintoma | Correção do relato |
|---|---|
| Parece plástico | Variar o roughness e pôr marcas de uso (manchas, riscos) |
| Imagem chapada | Reforçar a luz principal |
| Objeto flutuando | Fazer encostar no chão |
| Vidro preto | Pôr uma luz clara atrás dele |

O artigo sugere ângulos de lente de 25 a 35 para objetos e de 40 a 60 para ambientes; ele não diz a unidade, então confira na sua ferramenta. A fonte traz uma instrução de instalação escrita para o agente e dois pedidos de exemplo. Não estão copiados aqui; se for usar o Bob, leia o repositório e a documentação oficial antes de instalar. Experimento 64. Fonte: https://x.com/bndrw88/status/2138279063932301318

## Referências de luz

Use referências de jogos e filmes. Um autor relata que referências de foto real pioraram o resultado. Boa luz e bom pós fazem modelos medianos parecerem bons.

## Controles ao vivo

Peça um painel com os parâmetros de luz, materiais, clima, câmera e pós como controles agrupados, com presets e alternância de antes e depois. Ajuste fino por slider é mais rápido que por pedido.

## Montagem de cena

- **O cômodo como código,** em medidas reais, com marcadores vazios onde entra cada prop gerado.
- **Preencher com modelos livres** (bibliotecas CC0) e props simples feitos em código.
- **Como pedir a decoração:** olhar antes as imagens de clima; grupos de 3 a 7 itens com alturas variadas, não fileiras; rotações levemente aleatórias; lógica do mundo real (xícaras perto da chaleira); grandes atrás, pequenos na frente; rota do herói livre; colisor só no que ele toca.
- **Encaixe por raycast:** depois de posicionar, um raio para baixo de cada item assenta-o na superfície; liste o que se moveu mais de 1 cm.

### Cenário com assets escaneados: qualidade média primeiro (relato do Nagi, não testado)

O Nagi diz que a biblioteca Megascans, da Quixel, ficou gratuita em 5 de novembro de 2026, inclusive para jogo comercial, com arquivos em glTF e FBX. Isso é afirmação do post: leia os termos na página oficial antes de pôr um asset no jogo. O que ele mediu e o método valem para qualquer biblioteca de escaneados:

- **A qualidade média basta para quase tudo.** O mesmo penhasco, em FBX, tem cerca de 1 milhão de polígonos e 371 MB na versão bruta e cerca de 3 mil polígonos e 5,4 MB na média. Monte a cena inteira na média e troque pela alta só o que fica perto da câmera.
- **Três armadilhas antes de baixar.** Malha aberta é oca atrás e embaixo: encoste numa parede ou enterre a base, e para rocha solta escolha malha fechada. O tamanho real engana: um monte de entulho que parece grande na miniatura tem 31 cm de largura. Miniatura em forma de esfera é material de chão, não modelo.
- **Quatro capturas da mesma câmera fixa.** Primeiro uma caixa cinza do lugar (no exemplo, um vale de 4 m de largura com a câmera a 1,6 m de altura). Depois as paredes, importadas em escala real e com a largura conferida (18 m no exemplo). Depois o chão com o material aplicado e as rochas escondendo a emenda entre parede e chão. Por fim a vegetação, agrupada em poucos pontos na base das rochas, não espalhada por igual. O exemplo usa só quatro assets, cerca de 94 MB no total, e proíbe modelar qualquer coisa nova.
- **Correções do relato.** Verso do penhasco ou céu aparecendo: gire o lado aberto para fora do quadro e sobreponha outro penhasco. Rocha flutuando ou fresta: enterre a base. Mesmo padrão lado a lado: gire, mude a escala e esconda metade de um deles. Folha que parece placa quadrada: a transparência do material está mal configurada.

Critério do relato: na última captura a caixa cinza não aparece, e as quatro mostram, em ordem, a caixa, a parede, o chão com a emenda e a vegetação. O post traz o pedido pronto para colar num agente e uma lista de 13 assets com os links. Nada disso está copiado aqui. Experimento 63. Fonte: https://x.com/nagi_aiwatch/status/2138497011167191286

## Leitura em câmera isométrica

- A luz pode fazer o trabalho do detalhe: sol direcional mais AO assado no lugar de ruído de textura.
- Separar figura e fundo: por contorno, por luz dramática ou por paleta.
- Formas grandes e estrutura de valores clara; corte o detalhe que atrapalha a leitura à distância.
- Revise capturas em tons de cinza: o personagem se destaca?

## Prompt "AAA": cuidado

Circula um pedido único que lista iluminação por HDRI, materiais PBR, sombras de contato, tone mapping, bloom e TAA. Ele mira realismo. Num jogo estilizado, teste termo a termo. O autor relata que mandar um link de referência não funcionou até usar o vocabulário certo.

## Sequência, não só imagem parada

Confira sequências de quadros atrás de cintilação, z-fighting e manchas de iluminação global. Esses defeitos não aparecem num screenshot.

## Shaders (exemplos em Godot)

- Água 2D estilizada: ruído FBM calculado na hora, com os brilhos vindos de um limiar aplicado ao ruído, não de pintura.
- Cristal e vidro simulados com truques de shader, sem ray tracing.
- Sem textura, quando der: pedra, madeira, metal, tecido e chama como shaders procedurais, sem gastar crédito de geração.

### Céu, água e grama de uma cena 2D com paleta curta (relato de Yolwoocle, feito à mão; não testado)

O autor recriou um desenho dele no Godot com poucas cores, o que proíbe o degradê liso. O fio descreve cada peça:

- **Água:** um ruído que rola somado a um degradê, mais realces para o reflexo do sol, e o resultado mapeado na paleta. A textura do ruído faz o papel do degradê.
- **Forma da nuvem:** ruído 1D e 2D para o contorno geral, combinado com um ruído de Worley com peso, que dá o aspecto de bolhas (e cria nuvenzinhas soltas), tudo reduzido a duas cores.
- **Sombra da nuvem:** tratar essa textura como profundidade (claro perto, escuro longe), calcular a inclinação em cada ponto e comparar com a direção do sol por produto escalar. Quanto mais a superfície encara o sol, mais clara. A camada de fundo usa a mesma forma, sem sombra.
- **Terreno:** um polígono gerado por ruído suave, usado também como forma de colisão, em vários corpos estáticos encadeados para o campo ficar contínuo.
- **Grama:** poucas lâminas desenhadas, balanço por shader de vértice, e o campo inteiro desenhado por instâncias (MultiMeshInstance2D). O limite é o dado por instância: cabem quatro números. Ele escolheu amplitude do balanço, velocidade do balanço, variante do desenho e índice na paleta. A cor é sorteada com peso pela altura da lâmina no morro, o que dá um degradê do claro ao escuro sem cor nova.

Número do relato: 6.000 lâminas a 60 fps num notebook que o autor chama de fraco. Meça na sua máquina alvo. O projeto e o código estão ligados no fim do fio. Experimento 56. Fonte: https://x.com/yolwoocle_/status/2138297802589425877
