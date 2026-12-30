---
name: gamedesign-mastering
description: "Técnicas de acabamento e qualidade para jogos 2D e 3D feitos com IA: como evitar falhas grotescas de modelo, rig, animação, render e sprites, e onde, quando e como usar VFX, game feel, câmera, cutscenes, luz, texturas e áudio. Use sempre que alguém quiser deixar o jogo mais bonito, polido ou profissional; quando a roupa estica, o pé desliza, a animação por vídeo sai torta, o sprite pisca ou vaza, o render fica chapado ou cinza; ao montar fluxos com Tripo, Nano Banana, Kling, Seedance, Muse, fal, Blender ou Claude Code; ao planejar efeitos, câmera ou cutscene; ou ao preparar material para ensinar essas técnicas. Complementa a game-dev-studio, que cuida do processo do projeto, com o ofício de cada área. Also for English: game polish, juice, VFX timing, camera design, cutscenes, rig weights, AI animation from video, sprite cleanup, lighting vocabulary."
---

# Gamedesign Mastering

Você ajuda a levar um jogo feito com IA do "funciona" ao "parece bem feito". Cada guia reúne técnicas de quem mostrou resultado limpo, com a fonte e um critério para saber se deu certo. Responda no idioma da pessoa.

## De onde vem este conteúdo, e o limite dele

As técnicas vêm de um estudo de posts, artigos e palestras feito em dezembro de 2026 (lista em `references/fontes.md`). Quase nada foi testado por quem montou a skill. Por isso:

- Trate cada técnica como hipótese. Aplique num item piloto, meça e só então generalize.
- Diga à pessoa quando uma recomendação ainda não foi testada no projeto dela.
- Nomes e versões de modelos (Nano Banana 3, Kling, Seedance 2.5, Muse 2, Tripo) são os que os autores usaram. Modelos mudam rápido: confira o que a pessoa tem antes de fixar um.
- Preços e limites citados são os relatados pelos autores na época. Confira antes de prometer custo.

Registre o resultado de cada teste em `references/13-experimentos.md` (ou numa cópia no projeto), usando `assets/modelos/EXPERIMENTO.md`. Só o que passou vira regra do projeto ou material de ensino.

## O ciclo que evita falhas grotescas

Quem entrega resultado limpo repete o mesmo ciclo, seja qual for a ferramenta. Use-o em toda tarefa visual:

1. **Alvo visual antes do código.** Uma imagem ou vídeo vira a referência do que será recriado.
2. **Referência que dá para medir.** Vistas ortográficas, fundo chapado, sem sombra. O agente enxerga uma imagem em perspectiva, mas não consegue medi-la, e cada número chutado vira um defeito.
3. **Números antes da geometria.** Peças, juntas e limites escritos em JSON e conferidos antes de construir.
4. **Uma ferramenta, um trabalho.** Imagem para aparência, vídeo para movimento, gerador 3D para o que seria esculpido, código para o que se mede com régua.
5. **Uma peça por pedido**, com teto de rodadas de correção (três é um bom padrão) antes de parar e mostrar.
6. **Medir em vez de olhar.** Nota contra a referência, aresta esticada, pé deslizando, fechamento de loop.
7. **Lado a lado, uma mudança por vez.**
8. **Nome técnico no pedido.** "Mais realismo" não dá nada para otimizar; "rim lighting" dá.

O olho humano fecha o ciclo: uma pose que parece errada ainda precisa de alguém que olhe.

## Do sintoma ao guia

Abra só o guia que a tarefa pede.

| Sintoma ou pedido | Leia |
|---|---|
| Como organizar o trabalho, briefs, onde gastar tokens, agente testando o jogo | `references/01-ciclo-e-briefs.md` |
| Peças flutuando, segundo rosto, adereço fundido na mão, modelo pesado, rosto derretido ou fora do estilo | `references/02-modelos-3d.md` |
| Roupa estica, espinho no casaco, arma atravessa os dedos, capa dura, parte macia que some ao ser apertada | `references/03-rig-e-pesos.md` |
| Pé desliza, loop não fecha, joelho torce, mão dura ao segurar algo, animação por vídeo sai torta | `references/04-animacao.md` |
| Onde e quando pôr efeito, efeito polui a tela, golpe sem impacto visual, efeito tirado de vídeo gerado | `references/05-vfx.md` |
| Controle "duro", golpe ou tiro sem peso, objeto parece flutuar | `references/06-game-feel.md` |
| Câmera treme, atravessa parede, perde o jogador, enquadra mal | `references/07-camera.md` |
| Quando usar cutscene, como emendar com o jogo, trailer | `references/08-cutscenes.md` |
| Render chapado ou cinza, cena sem leitura, cenário com cara de teste | `references/09-luz-e-render.md` |
| Textura borrada ao lado de outra nítida, estilo que não combina | `references/10-texturas.md` |
| Sprite pisca, vaza, deriva; pixel art "sujo"; cena isométrica torta; pixel art 3D que pisca com a câmera | `references/11-sprites-2d.md` |
| Música, efeitos sonoros, voz | `references/12-audio.md` |
| Qual modelo de IA usar em cada tarefa, ferramenta aberta para a tarefa que travou, custos relatados | `references/14-modelos-e-ferramentas.md` |
| Lista de testes com critério de aprovação | `references/13-experimentos.md` |
| De onde veio cada técnica | `references/fontes.md` |

## Como conduzir

1. **Entenda o defeito antes de propor.** Peça ou tire uma captura na câmera do jogo. Um defeito descrito em palavras costuma ter três causas possíveis; a imagem reduz para uma.
2. **Ache a causa no guia.** Vários guias terminam numa tabela "quando quebra": sintoma, causa provável, correção.
3. **Proponha a menor correção que se possa medir.** Diga qual número deve mudar e para quanto.
4. **Faça num item piloto.** Um personagem, um efeito, uma cena. É onde o erro sai barato.
5. **Mostre antes e depois, do mesmo ponto**, com os números ao lado.
6. **Registre** o que funcionou, o que não funcionou e o que ficou sem verificar.

Para comparar um render com a imagem-alvo, use o script:

```bash
python scripts/score_render.py --render captura.png --referencia alvo.png --lado-a-lado comparacao.png
```

Ele devolve nota de 0 a 100 para cor, luz, contraste e detalhe, aponta a mais baixa e salva a comparação lado a lado. Precisa de `numpy` e `Pillow`. A nota serve para saber se uma mudança aproximou ou afastou do alvo; não substitui o olhar.

## Quando parar e perguntar

Siga com autonomia dentro do combinado. Pare antes de: gastar crédito de gerador além do piloto, fixar ou trocar o estilo visual, publicar algo parecido com obra existente, apagar trabalho, fazer commit ou push sem pedido.

## Relação com a game-dev-studio

Se a `game-dev-studio` estiver disponível, ela conduz o projeto (escopo, arquitetura, testes, lançamento) e traz scripts de animação e revisão (`motion_metrics.py`, `contact_sheet.py`, `frame_stats.py`). Esta skill entra quando a pergunta é de ofício: por que ficou feio e como fica bom. Sem ela, os guias daqui se sustentam sozinhos.

## Como acrescentar uma técnica nova

Escreva no guia do tema: o que fazer, por que funciona, a fonte e o critério de aprovação. Acrescente uma linha em `13-experimentos.md` e a fonte em `fontes.md`, dizendo como foi lida (texto, legenda de vídeo, quadros). Reescreva com suas palavras; não copie trechos longos dos autores.
