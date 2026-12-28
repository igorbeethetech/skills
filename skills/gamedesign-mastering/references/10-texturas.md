# Texturas e materiais

Textura boa é primeiro textura consistente. Se dois objetos na mesma cena têm densidades de texel muito diferentes, um fica nítido e o outro borrado, e o conjunto parece amador. Fontes: artigos sobre densidade de texel e trim sheets (trechos), Kevin Ngo, Kensei, rewind.

## Consistência

- **Densidade de texel fixa por projeto.** Defina quantos pixels de textura por metro e mantenha em todos os assets. Com câmera fixa (isométrica, top-down), calcule a partir do tamanho do objeto na tela.
- **Chave de estilo.** Uma imagem aprovada acompanha quase todo pedido de imagem como referência.
- **Prompts aprovados guardados.** Um JSON com os prompts que funcionaram, reutilizado nas próximas gerações.
- **Coerência vence detalhe.** Peças medianas da mesma família parecem melhores que peças ótimas de famílias diferentes.

## Trim sheets

Uma textura com vários elementos (faixas de madeira, metal, molduras) reaproveitada em muitas malhas. Reduz memória e mantém o estilo coeso. Um bom trim sheet respeita a densidade de texel do projeto: a mesma faixa em mais de um tamanho, para caber em peças de escalas diferentes. Geradores 3D entregam UVs e texturas únicas por modelo; para um kit modular, reabra as UVs das faces duras sobre o trim sheet.

## Mapas

- **Conjunto num pedido só.** Um pedido de material a um modelo de imagem pode devolver mapas combinados de cor, normais e roughness. Ao mover a luz, o normal map faz as lascas pegarem brilho e o roughness espalha o reflexo. Confira movendo a luz, não numa imagem parada.
- **Assar do original.** Decime uma cópia do modelo e asse cor e normal map do original nela: detalhe preservado com poucos triângulos.
- **Atlas de materiais.** Juntar materiais num atlas reduz draw calls.
- **Normal map em sprite 2D.** Uma segunda imagem que registra para onde cada pixel está virado permite que a engine ilumine o sprite de verdade.

## Onde economizar

- **Sem textura, quando der.** Pedra, madeira, metal, tecido e chama como shaders procedurais.
- **Texturas livres em tamanho real.** Bibliotecas CC0, mapeadas em escala real, continuam coerentes mesmo num mundo ampliado.
- **Props pequenos:** modelar no Blender e texturizar no gerador com referências do mesmo estilo sai mais barato que gerar o modelo inteiro.
- **Personagens de fundo:** pular a textura e pintar chapado na engine.

## Ferramentas citadas (Blender, não testadas aqui)

Ucupaint para camadas de pintura, Material Combiner para atlas, UVgami para UV automático.

## Limites de engine

No Roblox, texturas de 1024 px são o tamanho seguro e os normal maps seguem o padrão OpenGL. Confira o padrão de normal map da sua engine antes de assar em lote.

## Conferência

- Lado a lado, na câmera do jogo, algum objeto está visivelmente mais nítido ou mais borrado que os vizinhos?
- Um asset novo destoa dos antigos?
- O material reage à luz quando ela se move?
