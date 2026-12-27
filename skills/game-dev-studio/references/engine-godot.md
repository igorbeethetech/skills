# Godot 4

Guia com base em projeto real (4.7) e na documentação. Confira a versão do projeto em `project.godot`.

## Comandos

```sh
godot --headless --path . --import                                   # clone novo, arte nova, class_name novo
godot --headless --path . --script res://tests/test_runner.gd        # script que estende SceneTree
godot --headless --path . --export-release "Windows Desktop" build/jogo.exe   # a pasta precisa existir
godot --path . --write-movie saida.avi --fixed-fps 60 --quit-after 600        # vídeo com passo fixo
godot --path . -- --shot=user://x.png --cena=vila                    # depois de "--": argumentos do SEU jogo
```

Leia os seus argumentos com `OS.get_cmdline_user_args()`. Captura precisa de janela: em `--headless` não há imagem.

Modelo de teste sem dependência, que descobre os métodos sozinho:

```gdscript
extends SceneTree
func _init() -> void:
	var falhas := 0
	for arq in DirAccess.get_files_at("res://tests/casos"):
		if not arq.ends_with(".gd"): continue
		var caso: Object = (load("res://tests/casos/" + arq) as GDScript).new()
		for m in caso.get_method_list():
			var nome: String = m.name
			if nome.begins_with("test_") and not caso.call(nome):
				falhas += 1
				printerr("FALHOU ", arq, " ", nome)
	quit(1 if falhas else 0)
```

Cada `test_*` devolve `true` quando passa. GUT e gdUnit4 são alternativas prontas.

## Estrutura

`systems/` regras com `class_name` e sem nós · `data/` `.tres` · `scenes/` · `view3d/` desenho · `autoload/` poucos singletons · `tools/` geradores (com `.gdignore`) · `tests/`

## Armadilhas

- Testes por `--script` não enxergam autoloads: mantenha regra em classe pura.
- `:=` a partir de `Variant` ou de ternário pode dar erro; declare o tipo.
- Lambda copia variáveis locais.
- `is_connected(f.bind(x))` não distingue o argumento do `bind`.
- `AnimationPlayer.play()` a cada quadro mata a mistura: troque `speed_scale`.
- Função anônima ligada ao `RenderingServer` precisa ser desligada em `_exit_tree`.
- `RenderingServer.frame_post_draw` pode não chegar com a janela coberta.
- Exportar por cima de executável aberto falha.
- Pasta com originais (`.blend`, zip, áudio bruto) leva `.gdignore`.

## Rede

`MultiplayerSpawner` e `MultiplayerSynchronizer` para estado visível; `@rpc("any_peer")` só para intenção, sempre validada em `multiplayer.is_server()`. No solo, o par offline já é servidor: o mesmo código serve.

## Visual e desempenho

- Forward+ para 3D em PC; Mobile ou Compatibility para aparelhos simples e web. Escolha cedo: luz e shaders mudam.
- `Viewport.scaling_3d_scale` baixa só o mundo e mantém a interface nítida.
- `MultiMesh` para o que repete; escreva `buffer` de uma vez, não instância por instância.
- `visibility_range` e LOD automático na importação.
- Pixel art: filtro nearest, `stretch` inteiro, snap ligado.
- Web: teste cedo, porque nem tudo do desktop está disponível.
