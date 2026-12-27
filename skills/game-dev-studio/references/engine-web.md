# Navegador: Phaser e three.js

Adaptação do método com base na documentação. Leia `package.json` e siga a versão instalada: a internet está cheia de exemplo antigo.

## Escolha

| Jogo | Base |
|---|---|
| 2D com cenas, física e tilemap | Phaser |
| 3D próprio | three.js (com Rapier, se precisar de física) |
| 3D com mais coisa pronta | Babylon.js ou PlayCanvas |
| Interface pesada, pouca animação | React ou HTML, com canvas só no jogo |

TypeScript e Vite dão verificação e retorno rápido.

## Estrutura

```
src/regras/    funções puras, sem DOM nem canvas   -> Vitest
src/render/    Phaser ou three.js, só lê o estado
src/entrada/   teclado, toque, controle -> intenções
src/ui/        HTML por cima do canvas: texto nítido e acessível
```

**Passo fixo** (60 por segundo) para a simulação e desenho com interpolação. Tela de 144 Hz não pode acelerar o jogo. Limite o tempo acumulado: a aba volta do fundo com um salto enorme.

## Testar

- Vitest para regras.
- Playwright abre o jogo, joga e fotografa. Exponha um gancho só em desenvolvimento, como `window.__jogo = { estado, passo(n), semente }`, para avançar sem esperar o relógio.
- Navegador de teste pode desenhar por software: bom para foto, ruim para medir fps.

## Phaser

- Pixel art: `render: { pixelArt: true }`, que desliga a suavização e liga o arredondamento. No Phaser 4, `roundPixels` vem desligado (na 3 vinha ligado).
- Uma cena por tela; interface em cena paralela.
- Atlas em vez de imagens soltas. Grupos reaproveitam objetos.

## three.js

- `GLTFLoader` com Draco ou Meshopt, texturas KTX2.
- `AnimationMixer` por personagem, `crossFadeTo` para misturar. Atualize com o tempo do quadro.
- `InstancedMesh` para o que repete. Veja `renderer.info.render.calls` e `triangles`.
- Libere com `dispose()` geometria, material e textura ao trocar de fase.
- Limite `setPixelRatio(Math.min(devicePixelRatio, 2))`.

## Particularidades

- Áudio só depois do primeiro toque.
- Orçamento de download: mostre algo jogável cedo e carregue o resto depois.
- Save em IndexedDB pode ser apagado pelo navegador: ofereça exportar.
- Toque, teclado e tela em pé pensados desde o começo.
- Tudo no cliente pode ser alterado: placar e compra são validados no servidor, e nenhuma chave vai no código da página.
- WebGL pode perder o contexto: trate o evento.
