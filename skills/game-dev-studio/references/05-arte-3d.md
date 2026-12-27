# Arte 3D

Sumário: 1 origem de cada peça · 2 direção visual · 3 prompts · 4 do gerador ao jogo · 5 orçamento · 6 raridade · 7 cenário e interiores · 8 luz e câmera

## 1. De onde vem cada peça

| Peça | Origem |
|---|---|
| Orgânica, entalhada, com pano ou figura | Gerador (Tripo, Meshy, Rodin, Hunyuan...) ou escultura |
| Lâmina fina, arco, corda, rede, tesoura | Script no Blender: geradores amassam e entortam |
| Tábua, mesa, barril, parede, ponte | Script: barato, exato, com variação |
| Muito repetida ou que balança (capim, árvore) | Script e instâncias |
| Versão rara de peça pronta | Derivar da comum: mesma família, sem novo gasto |

Duas falhas do gerador na mesma peça: mude de método. Insistir custa mais que modelar.

## 2. Direção visual

- **Silhueta antes de detalhe.** Em câmera alta, engrosse cabo e lâmina um pouco além do real.
- **Mesma mão em tudo.** Passe toda textura pelo mesmo acabamento (`scripts/painterly.py`) e pela mesma paleta. Proteja olhos, boca e runas com máscara.
- **Luz pintada na quina, sombra fria na fresta** aproximam peças feitas de formas diferentes.
- **Imperfeição proposital:** tábua empenada, quina gasta, espaçamento irregular.
- **Material verdadeiro:** veio ao longo da tábua, pelo no sentido do corpo.
- **Hierarquia:** personagem > item útil > cenário > chão, em contraste e saturação.

## 3. Prompts

Pedido:

```
A single [objeto, época e função]: [forma principal], [materiais], [proporção em número ou fração],
[dois ou três detalhes que definem a silhueta].
[bloco de estilo do projeto, sempre idêntico]
Evenly lit from all sides. Single object only, no floor, no background.
```

Exemplo de bloco de estilo pintado:

```
Stylized hand-painted game asset, painterly texture with soft brush strokes, light painted on the edges
and cool shadows in the recesses, bold clean silhouette, slightly worn.
```

Negativo comum: `photorealistic, photo scan, noisy scratches, text, letters, base, pedestal, hand, character, multiple objects, toy proportions`

| Resultado ruim | Mudança |
|---|---|
| Proporção errada | Fração escrita: "the blade is three quarters of the total length". "Chunky" e "broad" encurtam |
| Duas lâminas ou peça em dobro | Diga o que há do outro lado: "the other side is completely empty"; "exactly one" |
| Rara parece de outro jogo | Repita a silhueta da comum; mude só material e ornamento |
| Lado escuro na textura | "Evenly lit"; ligue a opção de retirar luz, se houver; corrija por script |
| Pedido recusado ou caindo | Texto curto, menos negativos, um ou dois por vez |
| Pele ou tapete vira bicho ou bloco | Faça por script |

Guarde **todo** pedido em `pedidos-3d.json` com id, texto, custo e motivo da recusa. No projeto de origem, 45 de 107 gerações de armas foram recusadas: reserve orçamento para refazer.

## 4. Do gerador ao jogo

1. Gere um pouco acima do teto de triângulos, com PBR.
2. `scripts/normalize_asset.py`: tamanho real, origem, eixo, malha, textura.
3. Acabamento comum na cor.
4. Se a redução riscar painel liso, **repasse a pintura do modelo cheio para o leve numa UV nova** (bake).
5. **Vitrine:** de perto, na mão, no chão, na câmera do jogo e à noite.
6. Folha com a família inteira. Peça que destoa volta.
7. Entrada por uma tabela de troca, com opção de voltar ao modelo antigo.
8. Confira colisão, encaixe na mão, sombra e tempo de quadro.

Convenções: metros, transformações aplicadas, nome estável, origem na base (objeto) ou no ponto da mão (arma). Arma nova muda alcance visual: troque as armas **antes** de ajustar golpes.

## 5. Orçamento de partida

Para câmera distante em PC. Ajuste pela medida real; celular pede bem menos.

| Peça | Triângulos | Textura |
|---|---|---|
| Arma | 1.500 a 4.000 | 1K |
| Arma rara | até 6.000 | 1K |
| Móvel | 800 a 3.000 | 512 a 1K |
| Cenário grande | 4.000 a 10.000 | 2K |
| Personagem principal | 15.000 a 40.000 | 2K |

A linha do personagem é referência geral; as outras vêm do projeto de origem.

## 6. Raridade

A arma continua reconhecível em todos os níveis. Suba **material e ornamento**, não a forma. Três modelos bastam para cinco níveis: o shader faz brilho de borda, fio aceso e runas. Repita a cor do nível onde a mão não cobre. Nunca dependa só de cor: use marcas no ícone. Defina paleta própria, legível sobre o seu chão.

## 7. Cenário e interiores

- Duas ou três versões de cada módulo de parede e piso.
- Não espelhe módulo com escala negativa: a luz inverte.
- Piso mais escuro que o móvel.
- Verifique objeto dentro de objeto, peça sem apoio e fogo no lugar errado: é o que revisor mais acha.
- Marco grande muda a silhueta do horizonte e serve de orientação.
- Terreno inclinado: enterre a base alguns centímetros.

## 8. Luz e câmera

- **Contraste de temperatura:** sol quente, ambiente frio. Resolve mais que efeito.
- Diorama: câmera em perspectiva com campo de visão baixo (perto de 26°) e longe.
- Sem céu para refletir, metal fica preto: baixe o metálico ou dê um ambiente de reflexo.
- Noite é azul e legível, não preta.
- Névoa leve separa planos.
- Efeitos de tela caros entram por último e com medida.
