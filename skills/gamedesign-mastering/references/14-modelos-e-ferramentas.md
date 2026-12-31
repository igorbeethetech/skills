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

## Ferramentas abertas por tarefa travada

Duas listas do mesmo autor (Nagi, ex-engenheiro de Unity), de dezembro de 2026: 20 repositórios para dar a um agente a base de um jogo 3D, e um mapa de 32 projetos abertos organizado pela tarefa em que o trabalho trava. Ele avisa que só rodou uma das ferramentas (o CurioMesh) e que escolheu as outras pela descrição oficial e pela licença. As licenças abaixo são as que ele relata; confira no repositório antes de usar. As listas completas, com os endereços, estão nas fontes.

A regra dele vale mais que a lista: não instale tudo. Troque só a peça que está travando e leve o jogo até o fim. O segundo post sugere colar a lista inteira no agente e deixar que ele instale; prefira escolher item por item e ler cada repositório antes.

| Onde trava | Ferramenta | Licença relatada | Serve quando | Não serve quando |
|---|---|---|---|---|
| O agente não enxerga o editor | Godot MCP, Unity MCP, MCP for Blender | Não informada | O agente precisa abrir o projeto, ler erros, criar cenas ou modelar de dentro do editor | Você ainda não leu o que cada servidor pode fazer na sua máquina |
| Ninguém joga a versão de navegador entre uma mudança e outra | Playwright | Não informada | O agente dirige o jogo no navegador, captura a tela e lê erros do console | O jogo não roda em navegador |
| Personagem novo sem esqueleto | UniRig | MIT | Prever ossos e pesos por IA, inclusive em animais | Sem placa CUDA de 8 GB ou mais; é código de pesquisa |
| Personagem parado como um poste | Mesh2Motion | Código MIT, movimentos CC0 | Pôr ossos e clipes prontos pelo navegador, com GLB na entrada e na saída | O jogo pede movimento próprio; aí vale a rota por vídeo do guia de animação |
| Dedos duros | Handcraft | MIT | Camada de dedos sobre a animação do braço | O esqueleto não tem ossos de dedo |
| Cabelo e saia rígidos | KawaiiPhysics | MIT | Projeto em Unreal | Outra engine; no Godot, veja o movimento secundário do guia de rig |
| Rocha ou tronco escaneado pesado demais | CurioMesh, no Blender | GPL-3.0 | Formas orgânicas: no teste do autor, uma rocha de 109 mil faces caiu para 4 mil quadriláteros quase sem diferença | Peças mecânicas: num guindaste de 609 partes sobraram 154 faces quebradas depois de 8 minutos de correção automática |
| GLB pesado para navegador | glTF Transform | MIT | Comprimir por linha de comando | Erro de forma; isso se corrige no Blender |
| Fase 3D sem bloqueio jogável | TrenchBroom com func_godot | GPL-3.0 e MIT | Montar a fase com caixas e levar ao Godot 4 para testar o jogo, não o visual | A fase já está modelada |
| Terreno aberto grande no Godot | Terrain3D | MIT | Terreno amplo com vegetação | O jogo é só de interiores |
| Inimigos com comportamento crescendo | LimboAI | MIT | Árvores de comportamento no Godot 4, quando os inimigos se multiplicam | Há poucos inimigos e um script simples resolve |
| Diálogo no meio da ação | Dialogic | MIT | Godot 4.5 ou mais novo | Jogo que é só novela visual; para isso ele indica o Ren'Py |
| Efeitos de partícula | Effekseer; TsubuNova | MIT | O primeiro tem plugins oficiais para Unity, Unreal e Godot; o segundo é um editor no navegador que o agente opera por MCP | No TsubuNova, projeto Godot sem .NET |
| Textura de material | Material Maker; ArmorPaint | MIT; zlib | Texturas por nós; pintura direta no modelo | No ArmorPaint, quem não compila o código paga pelo programa pronto |
| Pixel art, mapa 2D e som provisório | Pixelorama, LDtk e jsfxr | MIT, MIT e Unlicense | Desenho e animação com folha de sprites; mapa com regras de ladrilho; efeito sonoro retrô em um clique | Luz que se move sobre o sprite: aí ele acrescenta o Laigter para gerar normal map |
| Jogo 3D em navegador sem motor | three.js com Rapier; Postprocessing, three.quarks e Tone.js | Não informada | Renderização e física separadas, com efeitos de tela, partículas e som por cima | O projeto já está num motor com exportação para web |

Duas armadilhas de licença que o autor destaca:

- Código e arte podem ter licenças diferentes no mesmo projeto. Um dos repositórios de exemplo que ele lista tem código livre e arte que não pode ser usada comercialmente.
- O que você cria com uma ferramenta GPL costuma ser seu. Embutir no jogo o código GPL ou os assets que vêm com ela é outra história.

Para aprender desmontando, ele indica os projetos de demonstração oficiais do Godot e um esqueleto aberto de RPG por turnos.

## Ferramentas e custos relatados

| Ferramenta | Para que serve em jogo | Custo relatado | Data | Fonte |
|---|---|---|---|---|
| Tripo H3.5 multivista, pela fal | Personagem 3D a partir de quatro vistas | US$ 0,40 por geração; remalha com bake a cerca de US$ 0,01 | 28/12/2026 | https://x.com/WhateverFruitSt/status/2137543754718331391 |
| Rig do Meshy, pela fal | Rig automático em esqueleto padrão com ossos de dedo | US$ 0,20 por personagem | 28/12/2026 | https://x.com/WhateverFruitSt/status/2137543754718331391 |
| glTF Transform | Comprimir texturas (KTX2) e geometria de GLB para navegador | Aberta, sem custo relatado | 28/12/2026 | https://x.com/WhateverFruitSt/status/2137543754718331391 |
| Wet Pixels, de DeadInternetStudios | Skill aberta de pixel art para agente: desenha o personagem, exporta a folha de sprites com os dados de quadro e confere paleta, pé deslizando, tremor de animação e contorno piscando | Aberta, sem custo relatado; um dos posts cita licença MIT | 31/12/2026 | https://x.com/hualin_ai/status/2138576124053512196 |

O uso das três primeiras está nos guias `02-modelos-3d.md` e `10-texturas.md`.

### Skill aberta de pixel art (Wet Pixels)

Relato de vários posts de 30 e 31 de dezembro de 2026, quase todos em chinês e com o mesmo texto de base, o que tem cara de divulgação combinada (não testado; o repositório não foi lido). O que dizem: é uma skill para Claude Code e Codex que desenha personagens em pixel art e exporta a folha de sprites com os dados de cada quadro, e essa parte só depende de Python com a biblioteca Pillow. Ela mira os defeitos antigos do pixel art gerado: paleta que não bate entre quadros, pé que desliza na caminhada, animação que treme, contorno que pisca e chuva que atravessa o telhado. Ligada ao Godot, promete luz 3D em tempo real, clima e ciclo de dia e noite sobre a cena 2D. Os posts falam de 1.900 a 2.800 estrelas no primeiro dia; o número não foi conferido e não diz nada sobre a qualidade.

Como usar sem acreditar de graça: os defeitos que ela promete conferir são os mesmos que o guia `11-sprites-2d.md` já mede. Rode a skill num personagem só e passe o resultado pelas conferências do guia 11. Antes disso, leia a skill inteira: ela é instrução que o agente segue dentro do seu projeto. O comando de uso e o de instalação estão nos posts e no repositório, e não foram copiados aqui. Experimento 66. Fonte: https://x.com/hualin_ai/status/2138576124053512196

### Pacote aberto de skills de jogo

O condz indica o repositório `gamedev-skills/awesome-gamedev-agent-skills`: 82 skills de desenvolvimento de jogos para agentes, com exemplos em Godot, Unity e Phaser, entre outras engines. Para acabamento ele destaca cinco: `game-feel`, `audio-design`, `camera-systems`, `input-systems` e `game-visuals`. Em 30/12/2026 o repositório aparecia no GitHub com licença Apache-2.0 e atualização no mesmo dia; só os dados da página foram conferidos, o conteúdo das skills não foi lido.

Antes de instalar: skill é instrução que o agente segue dentro do seu projeto. Leia as que for usar, instale só essas e compare com o que este guia já diz. O comando de instalação está no artigo e na página do repositório, e não foi copiado aqui. Fonte: https://x.com/condzxyz/status/2138294800382136345

## Quando quebra

| Sintoma | Causa provável | Correção |
|---|---|---|
| Sessões lentas ou caras em tarefa simples | Modelo mais forte e esforço máximo usados para tudo | Medir a mesma tarefa em dois modelos e fixar a divisão por tipo de tarefa |
| Ferramenta aberta impede vender o jogo | Arte com licença não comercial, ou código GPL embutido no jogo | Conferir a licença do código e a dos assets em separado, antes de usar |
| Dez ferramentas instaladas e nenhuma dominada | Lista inteira instalada de uma vez | Trocar só a peça que trava, uma por vez, com experimento |
| Custo real muito diferente do relatado | Preço ou limite mudou desde a data do relato | Conferir a página de preços antes de prometer |
