# Ciclo, planejamento e briefs

Como organizar o trabalho para que o agente erre pouco e o erro apareça cedo. Fontes principais: Kensei (guias de 15 e de 14 passos), rewind, RevStudio, Mike Yan.

## Antes de pedir qualquer coisa

**Escolha um jogo em que o 3D gerado vai bem.** Geradores acertam objetos sólidos (uma torradeira, um gato) e erram detalhe fino e solto: fios de cabelo, tecido, grama alta. Desenhe o jogo em torno de poucos objetos fortes com espaço em volta.

**Escreva o jogo em uma página.** Loop central, escala do mundo, fases. Todo brief aponta para essa página, para o agente não adivinhar o que o jogo é.

**Dê um trabalho a cada ferramenta.**

| Trabalho | Ferramenta típica |
|---|---|
| Aparência, folhas de referência, conceito | Modelo de imagem |
| Movimento de referência | Modelo de vídeo |
| Formas orgânicas (personagens, criaturas) | Gerador 3D |
| Formas mensuráveis (paredes, armas, móveis, ruas) | Código no Blender |
| Limpeza, rig, pesos, clipes, exportação | Código no Blender |
| Sistemas do jogo | Agente de código na engine |

Regra de custo: o gerador só faz o que o código não faz bem.

## Um brief por sistema

Um brief grande estoura o limite da sessão no meio do caminho. Um autor relata 39 minutos e US$ 10,30 num brief que parou pela metade; briefs pequenos resolveram e baratearam.

Todo brief começa com o mesmo cabeçalho (modelo em `assets/modelos/BRIEF.md`):

- o que o projeto é e o que já funciona;
- uma única tarefa;
- não reler nem reconstruir o que funciona;
- reaproveitar os scripts auxiliares que já existem;
- abrir todo screenshot tirado;
- parar e escrever o erro exato se um passo falhar duas vezes;
- registrar no fim, em até 15 linhas, o que funciona agora, como foi verificado e o que ainda está errado.

Coloque no arquivo de regras do projeto (CLAUDE.md ou equivalente) o que nunca muda: unidades, eixo "para frente", orçamento de triângulos, formato dos renders de conferência, teto de rodadas.

Use o modelo mais forte para contornos, juntas, luz e animação, e um mais barato para peças simples.

## Olhar, depois medir

O render mostra o que parece errado. Não mostra o que está alguns centímetros fora. Exemplos relatados:

- uma ponte parecia certa e flutuava 2,8 m acima do balcão;
- um item coletável estava a 4,8 m de altura para uma heroína que pula 2 m;
- um pano tinha volume 1,2 m à frente do próprio plano, e a heroína escalava por dentro dele.

Peça os dois em todo passo visual: o screenshot e os números ao lado (alturas, distâncias, velocidades, triângulos).

## Onde gastar esforço e tokens

- **Só onde o jogador olha.** Detalhe nos lugares icônicos; o resto fica simples.
- **Biblioteca antes de modelar.** Shaders, animações e vegetação gratuitos primeiro. Vale pedir ao agente uma ferramenta que recomenda da biblioteca própria antes de gerar algo novo.
- **Crítica com teto.** Um segundo modelo critica cada peça, em no máximo uma ou duas rodadas.
- **O modelo mais caro só no que pesa:** luz, pós-processamento, cutscenes, animação.
- **Boa luz e bom pós salvam modelo mediano.** O inverso não vale.

## Consistência registrada

- Um JSON com os prompts de imagem que funcionaram, reutilizado nas gerações seguintes, evita que o estilo derive.
- Um log de shaders e VFX mantém o visual igual na semana seis.
- Se tudo é feito em código, mantenha um livro de regras de estilo: paleta, inclinação de telhado, espessura de parede.
- Jogue cada build, anote o que parece estranho e devolva a lista ao agente.

## Existir primeiro, polir depois

Uma caixa cinza jogável vale mais que um mockup bonito. Entregue a versão feia que funciona antes de polir qualquer coisa.

## Ferramentas de ajuste ao vivo

Peça ao agente, junto com o recurso, um painel que exponha os parâmetros relevantes como controles agrupados por tema, com presets e alternância de antes e depois. Um ajuste que custaria dezenas de pedidos sai movendo um controle.

## Originalidade

Resultado "feito inteiro por IA" pode sair parecido demais com um jogo existente; num caso público, leitores apontaram cópia de outro jogo indie. Antes de publicar ou ensinar um resultado, compare com as referências usadas e mude o que estiver reconhecível.
