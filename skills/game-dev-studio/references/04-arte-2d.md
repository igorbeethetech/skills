# Arte 2D e pixel art

## Regras de base

- **Grade única:** tamanho de tile, de personagem e resolução base fechados antes do primeiro lote. Pixels de tamanhos diferentes na mesma tela denunciam mistura.
- Pixel art: filtro nearest, escala inteira, sem mipmap, transparência binária.
- **Valor antes de cor.** Em tons de cinza, o personagem ainda se separa do chão? O chão é a área mais calma da tela.
- Contorno em tom escuro da própria cor costuma integrar melhor que preto.
- Duas ou três cores por superfície; detalhe na borda e no foco.
- Uma direção de luz para tudo, inclusive ícones.

## Processo

1. **Alvo:** personagem, casa, árvore, chão. Julgue em 1x e 2x, dentro do jogo.
2. **Referência fixa:** a peça aprovada acompanha todo pedido seguinte.
3. **Lote por família**, com lista (`id, tamanho, âncora, origem, situação, licença`).
4. **Importação por script:** confere tamanho, pé, transparência e cor fora da paleta.
5. **Folha de contato** (`scripts/contact_sheet.py --pixel`) e captura no jogo.

## Personagem que segura coisas

É onde a IA mais erra.

- Gere um **estado do personagem já com o item na mão** e derive parado, andar e golpe dele. Ícone colado por cima do boneco parece colado.
- O item fica **na mesma mão** do começo ao fim. Confira cada direção.
- **Não espelhe** quem segura algo: a mão troca. Gere o outro lado, ou aceite a troca como decisão de estilo.
- De costas, peça a direção à parte e descreva onde ficam os braços.
- Primeiro e último quadro do golpe iguais à pose parada.
- Golpe por quadros-chave: parado, erguido, impacto; interpole entre eles.
- Consertou um quadro? Releia a sequência inteira. Correção isolada cria pulo.

Alertas automáticos bons: pé que muda de altura, corpo que cresce, cor fora da paleta, item que some.

## Cenário

| Problema | Saída |
|---|---|
| Emenda visível no chão | Repita 3x3 e olhe; use variações e enfeites por contexto |
| Construção em perspectiva errada | "front elevation, not isometric" e referência no ângulo certo |
| Objeto cortado | Peça o objeto inteiro com margem de alguns pixels |
| Pixel grosso em imagem grande | Gere no tamanho exato, sem ampliar |
| Porta menor que o herói | Dê a altura da porta em pixels no pedido |
| Inverno e noite | Edite a peça aprovada; não gere outra |

Cada construção precisa de um sinal na **silhueta** (fumaça, galhada, roda), porque a fachada some de longe.

## Sem gerador

Pacotes com licença clara, formas geométricas com paleta forte, 3D renderizado em sprites, ou desenho por código. Um estilo simples e consistente vale mais que um pacote bonito que não combina com o resto.
