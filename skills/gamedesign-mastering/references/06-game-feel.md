# Game feel

Feedback de acerto melhora o jogo mesmo quando o jogador não percebe por quê. Tem dose: em excesso cansa e dá dor de cabeça. Fontes: André Cardoso (vídeo lido quadro a quadro), respostas do thread, Daniel Holden, Kevin Ngo.

## Camadas, uma por vez

Sobre a mesma cena de combate, some uma camada de cada vez e compare:

1. feedback do ataque (rastro, flash, som);
2. reação do inimigo (recuo, pisca, deforma);
3. tremor de câmera;
4. feedback de UI (número, barra, ícone);
5. mudança de câmera (aproximação, enquadramento do golpe).

Feche com um antes e depois. Somar tudo de uma vez esconde qual camada está ajudando.

## Dose

- **Gradue pela importância.** Pausa de impacto forte ao acertar a fraqueza do inimigo e quase nula contra resistência: o jogador sente a diferença sem ler número.
- **Pausa de impacto com parcimônia.** Guarde para os momentos de mais peso.
- **Ofereça desligar** tremor e flashes nas opções.

## Tolerância de entrada

- **Coyote time:** aceitar o pulo por alguns quadros (cerca de 5 a 10) depois de sair da borda.
- **Buffer de input:** guardar o comando dado um pouco antes de ele ser possível e executar assim que puder.
- O buffer vale para pulo, ataque, esquiva e menus.

Sem isso, o jogador sente que apertou na hora certa e o jogo negou.

## Molas no lugar de tween

Emendar dois tweens zera a velocidade na junção e aparece como tranco na câmera ou na UI. Uma mola-amortecedor acelera, assenta e pode passar do ponto, com rigidez e amortecimento ajustáveis. Use em câmera, UI e qualquer coisa que siga um alvo.

## Peso

- **Atraso dá peso.** Um barco parecia flutuar acima da água. A correção relatada: amostrar a altura das ondas em vários pontos sob o casco, ajustar um plano a eles para obter altura, inclinação e rolagem, e deixar o barco atrasar em relação às ondas.
- **Ação sobreposta.** Quando o personagem se abaixa, a cabeça lidera, a gola segue e o cabo continua balançando. Partes diferentes param em tempos diferentes.
- **Escala com massa.** Ao mudar o tamanho de um objeto físico, mude a massa com o volume e mantenha-o apoiado na superfície.

## Conferência

- Cada camada melhora a leitura do golpe em teste com jogador?
- Dá para jogar dez minutos sem cansar?
- O comando apertado "quase na hora" é aceito?
- Algum movimento de câmera ou UI dá tranco na emenda?
