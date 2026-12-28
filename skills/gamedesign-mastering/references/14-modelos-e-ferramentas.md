# Modelos e ferramentas de IA

Dicas de uso de modelos e ferramentas novas que não cabem num guia de ofício. Tudo aqui é relato de quem usou, com a data: modelos, preços e limites mudam em semanas. Nada foi testado por quem montou esta skill. Antes de adotar, rode o experimento correspondente em `13-experimentos.md` no seu projeto.

## Dividir o trabalho entre modelos

Dois relatos de 28 de dezembro de 2026 apontam na mesma direção: um modelo só para tudo não é a escolha mais rápida nem a mais barata.

| Quem relata | Divisão | O que diz ganhar | Fonte |
|---|---|---|---|
| condz, que atribui a dica a Daniel Rochetti, da fal | Opus 5.5 para texto, código e áudio; Opus 5.6 para visual, 3D e animação. Ele usa o esforço "High" | Fica mais rápido com o mesmo resultado. Sem números | https://x.com/condzxyz/status/2137583906949919049 |
| Danny Limanseta | Opus 5.6 no esforço mais alto como modelo do dia a dia e para UI, VFX e transições; Astra 6.3 para modelos 3D realistas, efeitos sonoros e rig; Gemini Neon para refatoração, desempenho e arquitetura; Tripo para modelos orgânicos; Suno para música e ChatGPT Images para imagens 2D, os dois com o Opus 5.6 escrevendo os prompts | Cada modelo no que faz melhor. Ele avisa que a lista é subjetiva e muda com o jogo | https://x.com/DannyLimanseta/status/2137599143615041855 |

Como usar sem acreditar de graça:

1. Escolha uma tarefa pequena de cada tipo do seu jogo (um sistema em código, um efeito, uma tela de UI, um ajuste de animação).
2. Rode a mesma tarefa, com o mesmo brief, nos modelos que você tem.
3. Anote o tempo até passar no critério da tarefa, o número de rodadas de correção e o custo.
4. Fixe a divisão num arquivo do projeto e reveja quando sair modelo novo.

Uma sugestão que apareceu nas respostas ao segundo relato, ainda sem resultado mostrado: usar um modelo com visão para assistir a vídeos do gameplay e apontar o que melhorar.

## Ferramentas e custos relatados

| Ferramenta | Para que serve em jogo | Custo relatado | Data | Fonte |
|---|---|---|---|---|
| Tripo H3.5 multivista, pela fal | Personagem 3D a partir de quatro vistas | US$ 0,40 por geração; remalha com bake a cerca de US$ 0,01 | 28/12/2026 | https://x.com/WhateverFruitSt/status/2137543754718331391 |
| Rig do Meshy, pela fal | Rig automático em esqueleto padrão com ossos de dedo | US$ 0,20 por personagem | 28/12/2026 | https://x.com/WhateverFruitSt/status/2137543754718331391 |
| glTF Transform | Comprimir texturas (KTX2) e geometria de GLB para navegador | Aberta, sem custo relatado | 28/12/2026 | https://x.com/WhateverFruitSt/status/2137543754718331391 |

O uso de cada uma está nos guias `02-modelos-3d.md` e `10-texturas.md`.

## Quando quebra

| Sintoma | Causa provável | Correção |
|---|---|---|
| Sessões lentas ou caras em tarefa simples | Modelo mais forte e esforço máximo usados para tudo | Medir a mesma tarefa em dois modelos e fixar a divisão por tipo de tarefa |
| Custo real muito diferente do relatado | Preço ou limite mudou desde a data do relato | Conferir a página de preços antes de prometer |
