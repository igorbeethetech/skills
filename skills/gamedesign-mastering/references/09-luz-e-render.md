# Luz e renderização

O ganho mais barato em render é pedir a técnica pelo nome e comparar antes e depois. Fontes: Mike Yan, Kevin Ngo, rewind, Chetan Ankola, Kensei, Gogna, Yolwoocle, artigos sobre Tunic, Hades e Diablo IV (trechos).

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

## Referências de luz

Use referências de jogos e filmes. Um autor relata que referências de foto real pioraram o resultado. Boa luz e bom pós fazem modelos medianos parecerem bons.

## Controles ao vivo

Peça um painel com os parâmetros de luz, materiais, clima, câmera e pós como controles agrupados, com presets e alternância de antes e depois. Ajuste fino por slider é mais rápido que por pedido.

## Montagem de cena

- **O cômodo como código,** em medidas reais, com marcadores vazios onde entra cada prop gerado.
- **Preencher com modelos livres** (bibliotecas CC0) e props simples feitos em código.
- **Como pedir a decoração:** olhar antes as imagens de clima; grupos de 3 a 7 itens com alturas variadas, não fileiras; rotações levemente aleatórias; lógica do mundo real (xícaras perto da chaleira); grandes atrás, pequenos na frente; rota do herói livre; colisor só no que ele toca.
- **Encaixe por raycast:** depois de posicionar, um raio para baixo de cada item assenta-o na superfície; liste o que se moveu mais de 1 cm.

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
