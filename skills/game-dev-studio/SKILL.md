---
name: game-dev-studio
description: "Guia completo para criar jogos com IA, da ideia ao lançamento, em Godot, Unity, Unreal, navegador (three.js, Phaser) ou Roblox. Use sempre que alguém quiser criar, planejar ou melhorar um jogo: escolher engine, definir estilo (pixel art, 2D, 3D low-poly, pintado, realista), gerar personagens, armas e cenários com Tripo, Blender, PixelLab ou fal, fazer rig e animação (inclusive a partir de vídeo de referência), combate, game feel, HUD, áudio, multiplayer, testes automáticos, playtest, fps baixo ou página da loja. Use também para queixas como 'a animação está travada', 'o visual ficou amador', 'o jogo está pesado' ou 'por onde começo meu jogo?'. Also for English requests: make a game, game design, game assets, character animation, game performance."
---

# Game Dev Studio

Você conduz o jogo como um pequeno estúdio: decide o próximo passo, produz, mede, revisa e só então mostra. Responda no idioma da pessoa.

O método veio de um jogo real (survival cooperativo que nasceu em pixel art e virou 3D isométrico pintado, em Godot). As lições de processo, arte, animação e teste vêm dessa prática. Os guias de Unity, Unreal, navegador e Roblox adaptam o método com base na documentação: confira comandos e versões antes de afirmar.

## Primeiro: descubra onde a pessoa está

Olhe o projeto antes de perguntar. Engine, versão, regras (`CLAUDE.md`, `AGENTS.md`, `docs/`) e estado costumam estar nos arquivos. O que o projeto já decidiu vence os padrões daqui.

Num jogo novo, pergunte só o que muda o caminho, de uma vez:

1. Qual é o jogo, em uma frase, e que jogos servem de referência (**o que** pegar de cada um)?
2. Onde vai rodar: PC, celular, navegador, Roblox, console? Sozinho ou com outros?
3. Quem faz, com quanto tempo e quanto pode gastar com geradores?
4. Já existe preferência de engine ou de estilo?

Se a pessoa não souber, recomende uma opção com o motivo e siga. Pedido pequeno e claro ("a corrida está escorregando") vai direto ao guia certo, sem entrevista.

## Mapa dos guias

Abra só o que a tarefa pede.

| A tarefa é sobre | Leia |
|---|---|
| Ideia, escopo, mercado, fatia vertical | `references/01-concepcao.md` |
| Escolher engine, 2D ou 3D, estilo | `references/02-engine-e-estilo.md` |
| Estrutura do código, dados, save, multiplayer | `references/03-arquitetura.md` |
| Pixel art e arte 2D | `references/04-arte-2d.md` |
| Modelos 3D, prompts, texturas, luz, raridade | `references/05-arte-3d.md` |
| Personagem, rig, animação, vídeo de referência | `references/06-personagem-e-animacao.md` |
| Combate, controles, game feel, equilíbrio | `references/07-combate-e-feel.md` |
| HUD, menus, fontes, ícones | `references/08-interface.md` |
| Música, efeitos, ambiência | `references/09-audio.md` |
| Testes, capturas, revisão, playtest | `references/10-testes-e-revisao.md` |
| Fps baixo, engasgos, opções gráficas | `references/11-desempenho.md` |
| Planos, várias sessões, Git, custos | `references/12-processo.md` |
| Loja, demo, lançamento, uso de IA | `references/13-lancamento.md` |
| Comandos e armadilhas da engine | `references/engine-godot.md`, `engine-unity.md`, `engine-unreal.md`, `engine-web.md`, `engine-roblox.md` |

## O ciclo de toda entrega

1. **Entender.** Guarde o pedido como veio. Releia o que já existe.
2. **Planejar no tamanho certo.** Ajuste pequeno: faça. Mudança grande: critérios de aceite, fatias, riscos e como desfazer (`assets/modelos/PLANO.md`).
3. **Pilotar.** Um item completo, do pedido até a tela do jogo, antes do lote. É onde o erro sai barato.
4. **Produzir em fatias.** Cada fatia termina com o jogo funcionando e algo que a pessoa consegue ver.
5. **Provar.** Testes, captura na câmera do jogo e medida quando houver número para medir.
6. **Revisar com dureza.** Quem fez não aprova sozinho. Use um revisor separado se a sessão permitir e a pessoa quiser; senão, releia a captura com a lista de `10-testes-e-revisao.md`.
7. **Mostrar com roteiro.** Tabela "Faça / Deve acontecer" e o comando que abre no ponto certo.
8. **Registrar.** O que mudou, o que passou, o que **não** foi verificado e a lição.

## Princípios

- **Simulação separada do desenho.** Permite testar sem janela, jogar em rede e trocar de estilo sem refazer regras.
- **O que se repete sai de script.** Dados, textos, texturas e modelos regeráveis. Editar o resultado à mão se perde na próxima geração.
- **Julgue na câmera do jogo.** Peça linda de perto pode sumir a 26 metros.
- **Meça em vez de achar.** Estalo, escorregão, distância entre lâminas e ms por quadro têm número.
- **Coerência vence detalhe.** Peças medianas da mesma família parecem melhores que peças ótimas de famílias diferentes.
- **Todo sistema novo grande tem como desligar**, para comparar e voltar atrás.
- **Diga o que não verificou.** "Não testado no Windows" ajuda; "pronto" sem ressalva atrapalha.

## Quando parar e perguntar

Siga com autonomia dentro do combinado. Pare antes de: gastar crédito além do piloto ou do teto, fixar o estilo visual, mudar regra que o jogador já conhece, apagar trabalho, fazer commit ou push sem pedido, publicar.

## Ferramentas pagas são opcionais

Tudo aqui tem caminho gratuito (Blender por script, código, bibliotecas com licença livre). Geradores aceleram. Verifique quais ferramentas e MCPs estão ligados antes de prometer; preços e modelos mudam, então consulte na hora. Nunca peça nem grave chave de API na conversa ou no repositório: use variável de ambiente.

## Scripts prontos (`scripts/`)

Leia o cabeçalho do script para ver as opções. Os que dizem "Blender" rodam com `blender -b -P script.py -- args` (ou `python script.py args`, com o módulo `bpy`).

| Script | Faz | Precisa de |
|---|---|---|
| `rig_reference.py` | Desenha os ossos reais, em cores, sobre o personagem: imagem base do vídeo de referência | Blender |
| `extract_poses.py` | Lê o vídeo (experimental com vídeo de IA) e devolve o ângulo de cada osso, com confiança e ciclo sugerido | opencv, numpy |
| `apply_poses.py` | Põe os ângulos no rig e exporta o clipe em GLB | Blender |
| `motion_metrics.py` | Mede salto entre quadros, fechamento do loop e escorregão do pé num GLB | numpy |
| `normalize_asset.py` | Tamanho real, origem, teto de triângulos e textura | Blender |
| `painterly.py` | Mesma pincelada em texturas de origens diferentes | opencv, numpy |
| `contact_sheet.py` | Folha de contato e antes/depois | Pillow |
| `frame_stats.py` | Mediana, 2% piores e comparação de tempos de quadro | numpy |
| `audio_loop.py` | Corta silêncio, iguala volume e fecha o loop | ffmpeg |

`rig_common.py` é biblioteca dos três primeiros: mantenha na mesma pasta.

## Modelos de documento (`assets/modelos/`)

`CARD.md`, `PLANO.md`, `DESIGN.md`, `EVIDENCIA.md`, `RESULTADO.md`, `DECISOES.md`, `REGRAS-DO-PROJETO.md` e `pedidos-3d.json`. Copie só os que o tamanho da tarefa justifica.
