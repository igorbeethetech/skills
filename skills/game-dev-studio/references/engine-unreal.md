# Unreal Engine 5

Adaptação do método com base na documentação. Confira a versão em `*.uproject` (`EngineAssociation`).

## Comandos

```sh
UnrealEditor-Cmd "C:/proj/Jogo.uproject" -ExecCmds="Automation RunTest Jogo.Regras;Quit" -ReportExportPath="C:/proj/relatorio" -unattended -nullrhi -log
RunUAT BuildCookRun -project="C:/proj/Jogo.uproject" -platform=Win64 -clientconfig=Shipping -build -cook -stage -pak -archive -archivedirectory="C:/build"
```

`-nullrhi` roda sem vídeo, então não serve para captura. Liste os testes no editor em Tools > Test Automation. Nomes e opções variam entre versões: se nada rodar, confira a página "Run Automation Tests" da sua.

## Estrutura

- **C++ para regra e base; Blueprint para montagem e ajuste.** Regra em Blueprint é difícil de comparar, revisar e gerar por IA.
- Dados em Data Assets e Data Tables (CSV ou JSON importado).
- Gameplay Ability System para jogo com muitas habilidades, custos e efeitos em rede. Para poucos golpes, é peso demais.
- Papéis de rede: GameMode só no servidor; GameState e PlayerState replicados; intenção por RPC `Server`, com validação.

## Trabalho com IA

- `.uasset` é binário: a IA não lê nem junta. Use C++, tabelas em texto e scripts Python do editor para importar e montar em lote.
- Git LFS ou Perforce desde o começo, com trava de arquivo.
- Recompilação ao vivo não cobre mudança de cabeçalho: feche o editor e compile.

## Arte e animação

- Unidade é **centímetro**, Z para cima. Exporte do Blender com escala conferida.
- FBX ou glTF. Nomes `SM_`, `SK_`, `M_`, `T_`, `A_`.
- IK Retargeter leva clipes entre esqueletos. Control Rig corrige pés e mãos. Motion Warping aproxima o golpe do alvo. Notifies marcam som e efeito; o dano continua nos dados.
- Nanite ajuda malha densa e estática; folhagem, transparência e personagens pedem medida.
- Lumen é caro. Para estilizado ou máquina simples, luz pré-calculada ou versão reduzida costuma bastar.

## Desempenho

`stat unit` (Game, Draw, GPU), `stat gpu` e Unreal Insights, em build Test ou Development fora do editor. Compilação de shader causa engasgo na primeira vez: prepare o cache de PSO.

## Vale a pena?

Para equipe de uma pessoa, reduza: um mapa, personagem do modelo inicial e assets prontos com licença. O visual vem rápido; a produção de conteúdo no mesmo nível não.
