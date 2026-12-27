# Unity

Adaptação do método com base na documentação. Confira a versão em `ProjectSettings/ProjectVersion.txt` e o pipeline (URP, HDRP ou Built-in) antes de escrever shader ou material.

## Comandos

```sh
Unity -runTests -batchmode -projectPath . -testPlatform EditMode -testResults resultados.xml
Unity -runTests -batchmode -projectPath . -testPlatform PlayMode -testResults play.xml
Unity -batchmode -quit -projectPath . -executeMethod Build.Windows -logFile build.log
```

`Unity` é o executável da versão do projeto, dentro do Unity Hub. Não junte `-quit` com `-runTests`. `Build.Windows` é um método estático seu, numa pasta `Editor`. Projeto aberto no editor trava a linha de comando. `-nographics` impede captura de tela.

## Estrutura

- Regras em C# puro, numa assembly própria (`.asmdef`) sem referência a cena. EditMode testa isso rápido.
- `ScriptableObject` para itens, golpes e inimigos. Trate como dado de leitura: mudança durante o jogo no editor fica gravada.
- `MonoBehaviour` fino: lê entrada, chama regra, mostra resultado.
- Prefabs pequenos e aninhados evitam conflito de cena.

## Trabalho com IA

- Editar YAML de cena e prefab à mão é frágil. Prefira script de editor que monta a cena, ou um MCP de Unity se estiver ligado.
- `.meta` sempre vai junto no Git. Apagar um quebra referências.
- Modo de serialização em texto (Force Text).

## Arte e animação

- FBX é o caminho padrão. GLB precisa de pacote (glTFast, por exemplo).
- Escala: 1 unidade = 1 metro. Confira o fator na importação.
- Rig **Humanoid** permite retarget entre personagens; **Generic** para bicho e máquina.
- Animator para locomoção com Blend Tree; root motion só se a regra do jogo aceitar que a animação mova o corpo.
- Pixel art: Point, sem compressão, Pixels Per Unit único e Pixel Perfect Camera.

## Desempenho

Profiler e Frame Debugger na build, não no editor. Suspeitos: `GetComponent` e `Find` por quadro, lixo de memória, sombras, transparência, materiais instanciados sem querer. SRP Batcher, instancing, LOD Group e pool de objetos resolvem boa parte.

## Rede

Netcode for GameObjects, Mirror, Fusion e outros. Escolha pelo tipo de jogo e mantenha a regra: cliente pede, servidor decide.
