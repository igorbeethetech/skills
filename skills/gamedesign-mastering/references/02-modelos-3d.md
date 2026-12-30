# Modelos 3D e personagens

A rota depende do objeto: código para o que se mede com régua, gerador para o que seria esculpido. Fonte principal: guia de 15 passos do Kensei; complementos de Rikard Lindström, rewind, Scott Foster e Captain Swish.

## Qual rota

| Objeto | Rota | Por quê |
|---|---|---|
| Armas, caixas, casas, veículos, móveis | Python no Blender | Medidas exatas, poucos triângulos, peças editáveis por número |
| Prédios e ruas inteiras | Um gerador com parâmetros e sementes | Imagem-para-3D devolve bases quase quadradas e textura ruidosa |
| Personagens e criaturas | Gerador a partir de folha de vistas | O agente copia mal forma orgânica: personagem por código sai como robô de brinquedo |
| Fios finos, textos, logos | Código | Geradores costumam descartar essas partes |

## Props por código

1. **Referência que dá para medir.** Peça vistas ortográficas (lado, frente, topo), mesma escala, fundo branco, cores chapadas, sem sombra, nada cortado. Folha em perspectiva faz as peças flutuarem.
2. **Números primeiro.** Peça uma lista de peças em JSON: início e fim ao longo do comprimento, altura, largura, cor e a qual peça se liga. Confira a lista: um número errado aqui custa uma linha; depois de modelar, custa refazer.
3. **Regras fixas no arquivo do projeto.** Unidade, origem, orçamento de triângulos, número máximo de materiais, chanfro, renders ortográficos lado a lado com a referência, teto de três rodadas.
4. **Uma peça por pedido, em sessão nova.** Um pedido do prop inteiro re-renderiza tudo a cada correção e enche o contexto.
5. **Conferir a montagem.** Imprimir o vão entre cada peça e a que ela se liga (deve ser zero), o total de triângulos e o tamanho total contra a lista.

### Prop com peças que giram (relato do Whatever Fruit Studios, não testado)

O estúdio gerou uma bicicleta num gerador 3D e jogou fora: pneu fora do aro, proporções erradas e peças que não giravam limpas em torno do eixo. A bicicleta que ficou saiu de um script com semente fixa, rodado no Blender sem interface. O que o relato acrescenta à rota por código:

- **Cada peça móvel é um nó separado e nomeado, com a origem no próprio eixo de rotação** (quadro, conjunto da direção, roda traseira, pedivela com os pedais como filhos). Origem fora do eixo faz a roda bambear ao girar.
- **Pontos de encaixe como objetos vazios nomeados** (punhos, pedais, selim), para prender o personagem depois sem medir de novo.
- **Varredura de folga antes de juntar as malhas.** Gire cada peça móvel uma volta inteira em passos de 5 graus e teste sobreposição de malha a cada passo, ignorando a zona do eixo e do rolamento (o relato usa 40 mm). O alvo é zero peças se atravessando.
- **Referência escalada por uma medida conhecida** (no caso, o diâmetro externo do pneu), não pelo tamanho do objeto inteiro.
- **Dois orçamentos de triângulos do mesmo script:** cerca de 17 mil para a tela de garagem e de 6 a 8 mil para o jogo.

O artigo traz o comando e os parâmetros de exportação. Não foram copiados aqui: veja a fonte e confira na documentação do Blender. Fonte: https://x.com/WhateverFruitSt/status/2137543754718331391

Para prédios, peça um gerador: uma função por tipo, com largura, profundidade, andares, telhado e cor como parâmetros, e várias sementes.

## Personagens por gerador

**A folha**

- Frente, lado direito e costas, ortográficas, mesma altura, pose em A, braços afastados, pernas separadas.
- Mãos vazias. O que estiver na mão se funde a ela. Adereços vão em folha própria.
- Fundo cinza claro, luz chapada, sem sombra, cor de cada peça de roupa nomeada.
- Só vistas verdadeiras. Ferramentas de imagem costumam espelhar um lado a partir do outro, e uma alça troca de lado.

**A geração**

- Cada vista no encaixe do lado que mostra. Vista no encaixe errado pode gerar um segundo rosto na nuca.
- Mande a vista de costas. Só com a frente, o gerador inventa cauda ou membro extra.
- Confira as vistas antes de enviar: vista errada é geração paga de novo.
- Pule a textura em personagens de fundo que serão pintados chapado na engine.

### Variante: não tocar na malha do personagem (relato do Whatever Fruit Studios, não testado)

A primeira tentativa do estúdio seguiu o caminho comum: gerar o personagem sem equipamento, decimar no Blender, dividir em sete partes para trocar cores, refazer UVs, reassar textura e modelar capacete e joelheiras à parte. O relato diz que isso estragou o modelo: equipamento com cara de parafusado, rosto e detalhe de superfície perdidos na decimação e no novo bake. O que funcionou para eles:

1. **Todo o equipamento vestido já nas imagens de referência** (capacete, luvas, joelheiras), nas quatro vistas em pose A. Isso vale para o que fica no corpo; o que vai na mão continua em folha própria.
2. **Remalha e bake do próprio gerador, com limite de faces,** no lugar de decimar e reassar no Blender. O relato pediu 15 mil faces e ficou com 18.526 triângulos.
3. **Rig automático num esqueleto padrão com ossos de dedo** (66 ossos, nomes do Mixamo), para os dedos fecharem em volta de um punho ou cabo e para reaproveitar clipes prontos.
4. **Empacotar sem abrir a malha, as UVs ou os pesos no Blender.**
5. **Troca de cor por máscara 2D sobre a textura,** com a malha inteira, em vez de dividir o personagem em partes.

Isso contradiz, para personagem gerado, o passo 4 da limpeza abaixo. Trate como um A/B: o mesmo personagem pelos dois caminhos, lado a lado, na câmera do jogo (experimento 34). Fonte: https://x.com/WhateverFruitSt/status/2137543754718331391

### Cabeça gerada à parte (relato de Scott Foster, não testado)

O autor media quanto a silhueta de frente do modelo batia com a da arte conceitual e relata ter saído de 71% para 92% no primeiro personagem dele. Ele não diz como mediu. Os passos do relato:

1. Vistas de frente, lado e costas da arte conceitual.
2. **Cabeça gerada sozinha, a partir de vistas em close; corpo gerado à parte.** Foi o passo que ele aponta como o de maior ganho: com o corpo inteiro numa geração só, o rosto saía realista demais para o estilo.
3. As duas partes em dois geradores (Tripo e Meshy), em malha alta, para escolher.
4. Retopologia e rig por um agente no Blender, via MCP.
5. As duas versões na engine, lado a lado.

O que isso acrescenta: o rosto ocupa poucos pixels numa folha de corpo inteiro, e o gerador preenche o que falta com o padrão dele. Um close dá ao gerador o rosto no estilo certo. O custo é uma emenda no pescoço, que o relato não comenta (uma resposta ao post aponta justamente o pescoço): planeje a emenda escondida por gola, lenço ou cabelo, e funda os vértices antes do rig. Para medir, renderize a vista de frente ortográfica na mesma escala da arte, tire a máscara das duas e compare as áreas (interseção sobre união). Experimento 53. Fonte: https://x.com/scottyfost/status/2138325515505197445

### Refino com revisor separado (relato de Captain Swish, não testado)

Para o modelo gerado que sai legível mas com cara de cera derretida, principalmente no rosto. O autor entregou ao agente as imagens de referência e o modelo e pediu refino em rodadas, com campos de distância (SDF), até bater com o desenho. As regras do pedido, com as palavras daqui:

- **Quem modela não se avalia.** Até quatro subagentes modelam; um revisor independente dá uma nota de 1 a 100 para fidelidade às referências e para anatomia.
- **Meta numérica:** as rodadas continuam até a nota chegar a 90.
- **Teto com parada:** depois de 9 rodadas o agente para e espera a pessoa confirmar se continua.

Ele relata cerca de 3 horas de refino sobre um modelo que o gerador fez em minutos, e achou que valeu. É uma imagem de antes e depois, de um autor só: a nota é dada por um modelo, então confirme com um lado a lado às cegas na câmera do jogo e anote tempo e custo (o guia `01-ciclo-e-briefs.md` trata de rodadas com teto). O texto do pedido está na fonte. Experimento 54. Fonte: https://x.com/_captainswish/status/2138328885414531140

## Limpeza antes de qualquer osso

1. Virar para o eixo da engine, pés no zero, altura real, aplicar transformações.
2. Fundir vértices por distância. Vértices duplicados na costura recebem pesos diferentes e rasgam em movimento.
3. Recalcular normais; listar faces invertidas, buracos e normais de comprimento zero.
4. Decimar uma cópia para o orçamento, manter UVs, assar cor e normal map do original nela.
5. Renderizar frente, lado e costas com grade de 5 cm.

Orçamentos relatados: até 20 mil triângulos por malha no Roblox, 40 a 70 mil para herói no Unity, 3 mil para multidão. Faça a cópia de multidão: num teste, 238 modelos completos na tela rodaram a 9 fps.

Para rocha, tronco e outras formas orgânicas escaneadas ou geradas, há um relato de retopologia automática no Blender com bom resultado, e mau resultado em peças mecânicas: veja "Ferramentas abertas por tarefa travada" em `14-modelos-e-ferramentas.md`.

## Custos relatados (confira antes de prometer)

No Tripo, em novembro de 2026: geometria multivista de 20 a 30 créditos, textura de 10 a 30, cerca de 60 créditos (US$ 0,60) com textura detalhada. Retopologia e auto-rig são cobrados à parte e podem ser feitos no Blender. Alternativa local: Hunyuan3D numa placa de vídeo, com rostos mais moles e mãos fundidas ao que seguram; a licença dele exclui algumas regiões.

Relato do Whatever Fruit Studios, de 28 de dezembro de 2026, por personagem: geração multivista do Tripo H3.5 pela fal a US$ 0,40, remalha com bake do Tripo a cerca de US$ 0,01 e rig do Meshy pela fal a US$ 0,20, total de US$ 0,61. São números do autor; confira os preços atuais.

## Atalho para objetos simples

Peça ao modelo de imagem textura, profundidade e normais de quatro ângulos numa só imagem e reconstrua a malha por código. Serve para props simples e como ponto de partida; falha em geometria complexa.

## Montagem de personagem em partes

Para armadura e arma, corte o modelo em partes (bibliotecas de malha em Python fazem cortes por plano), faça a ponta da lança no gerador e a haste e as tiras em código. Detalhes em `03-rig-e-pesos.md`.

## Quando quebra

| Sintoma | Causa provável | Correção |
|---|---|---|
| Peças do prop flutuam | Folha em perspectiva | Vistas ortográficas e lista de números |
| Sessão estoura num prop | Pedido do prop inteiro | Uma peça por pedido, renders pequenos |
| Segundo rosto na nuca | Vista no encaixe errado | Cada vista no seu encaixe |
| Cauda ou membro extra | Gerador só viu a frente | Enviar a vista de costas |
| Adereço fundido na mão | Mão ocupada na folha | Mãos vazias, adereço em folha própria |
| Discos brancos ou triângulos pretos | Normais de comprimento zero | Recalcular normais na limpeza |
| Fios, textos e logos sumiram | Gerador descarta detalhe fino | Fazer em código |
| Roda ou pedal atravessa o quadro ao girar | Origem fora do eixo ou folga nunca testada | Origem no eixo e varredura de folga em passos de 5 graus |
| Rosto e detalhe somem depois da limpeza | Decimação e novo bake no Blender sobre personagem gerado | Remalha e bake do próprio gerador, com limite de faces |
| Equipamento com cara de parafusado | Capacete e proteções modelados à parte | Equipamento vestido já nas imagens de referência |
| Rosto realista demais para o estilo do resto do corpo | Corpo inteiro numa geração só; o rosto ocupa poucos pixels da folha | Cabeça gerada à parte, de vistas em close, e emenda escondida no pescoço |
| Modelo legível, mas com cara de cera derretida | Superfície mole do gerador | Refino em rodadas com revisor separado, nota alvo e teto de rodadas |
| Botas apontando para trás | Pé invertido no modelo | Girar o pé 180 graus antes do rig |
