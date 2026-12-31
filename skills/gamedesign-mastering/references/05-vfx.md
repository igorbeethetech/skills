# VFX: onde, quando e como

O tamanho do efeito acompanha o peso da ação no jogo: golpe básico pequeno, habilidade decisiva grande. É a regra central do guia de estilo de VFX de League of Legends (lido por um resumo de dez dicas). Outras fontes: geodraws, Kevin Ngo, Mike Yan.

## Onde e quando

- **Todo efeito tem uma causa no gameplay.** Efeito sem causa é ruído e atrapalha a leitura.
- **Efeito grande só para o que muda a partida.** Um ataque básico tão brilhante quanto uma habilidade final confunde a hierarquia.
- **Um elemento primário comunica; os secundários reforçam o tema.**
- **O efeito some assim que termina de comunicar.**

Pergunte de cada efeito: o que ele avisa ao jogador? Se a resposta for "nada", ele é enfeite e deve ser discreto ou sair.

## As dez regras

| Tema | Regra |
|---|---|
| Foco | Primário: valores altos, silhueta clara, alta opacidade, ponto focal nítido. Secundário: valores baixos, pouca opacidade, formas simples e borradas, movimento sutil |
| Importância | O tamanho do efeito segue a importância do ataque |
| Valor | Sem preto puro nem branco puro; tons médios no corpo; o pico só no flash do impacto |
| Iluminação | Um brilho de emissão localizado amplia a faixa de valor e pode sinalizar força, direção e duração restante |
| Saturação | Cenário baixo e apagado, UI controlada, VFX com teto mais alto, para se destacar no combate |
| Cores | Uma cor domina; a complementar entra dessaturada, em pequenos realces |
| Formas | Pintadas à mão, misturando bordas duras e suaves; evitar textura fotográfica ou ruído procedural; não empilhar muitas formas com alfa |
| Movimento | Borrão direcional, ou a borda de ataque como a parte mais clara e contrastada |
| Timing | Três estágios: antecipação curta, pico de impacto com valor e saturação cheios ainda no primeiro quarto da vida do efeito, dissipação suave. Curva linear prejudica |
| Duração | Efeito curto: partícula que sobra causa overdraw e polui a área de combate |

## Ordem de construção

1. Deixe a animação guiar a sequência do efeito.
2. Bloqueie o timing com malhas e materiais básicos, sem polir.
3. Acrescente rastros e o efeito de acerto no alvo.
4. Mantenha um tema. Um elemento que "surge do nada" quebra a sequência; prefira escalar o mesmo motivo.
5. Junte referências e marque o que chama atenção em cada uma.
6. Pinte por cima de um screenshot para definir cores e formas.
7. Polimento: aperte o timing, ajuste o contraste de valor, equilibre a cor.
8. Por último, tremor de câmera e um quadro de flash. São difíceis de acertar e ficam para o fim.

## Com IA

- **Keyframes, vídeo, shader.** Gere quadros-chave do efeito num modelo de imagem, transforme em vídeo num modelo rápido, repita até gostar e só então peça ao agente para recriar como efeito em tempo real (shader ou partículas). Compare lado a lado.
- **Do vídeo gerado à folha transparente (relato de Mike Yan, não testado).** Em vez de recriar o efeito em shader, ele aproveita os próprios quadros do vídeo. Os passos do relato: captura de tela do personagem na pose de preparar o golpe; um modelo de vídeo gera o golpe a partir dela, com o estilo do efeito descrito pelo material e pelo gesto (no caso dele, tinta de pincel de caligrafia sobre o piso claro da cena); o agente separa o vídeo quadro a quadro, apaga fundo e personagem e deixa só o efeito; os quadros viram uma folha de sprites com transparência. A partir daí o efeito é uma camada do jogo: posição, escala, direção e tempo são ajustados na engine, sem gerar vídeo novo. O ajuste que ele destaca é de poucos quadros: antecipação um pouco mais lenta, golpe mais rápido, impacto segurado por alguns quadros e a tinta demorando a sumir. Confira a folha sobre um fundo claro e um escuro, porque resto de fundo e borda suja só aparecem num dos dois, e pause no impacto: o quadro parado deve ler sozinho. O relato usa o Muse Video 2 e o Codex; o texto do pedido de estilo está na fonte. Experimento 52. Fonte: https://x.com/mikewty/status/2138381554326065447
- **Reaproveitar os quadros num efeito menor, preso a um evento da animação (relato de Mike Yan, não testado).** Um dia depois da folha de tinta acima, ele fez o respingo de corrida do mesmo personagem sem gerar nada novo: tirou 6 quadros do respingo original e prendeu a sequência a cada passada, no instante em que o pé toca o chão. A altura da onda segue uma curva em parábola ao longo de 200 ms (sobe, chega ao topo e desce), e 8 gotas saem do ponto de contato, cada uma com a sua trajetória. O que o relato sugere: o efeito de locomoção nasce do mesmo material do efeito de ataque, então o estilo não destoa, e quem dispara o efeito é o contato do pé, não um relógio. Confira pausando no quadro de contato de cada pé: o respingo nasce nesse quadro e sob o pé certo. Mude a velocidade da corrida e veja se ele continua casado com a passada. Nada do respingo deve sobrar na tela muito depois dos 200 ms. O relato não diz como o instante da passada é detectado; o caminho usual é um evento marcado na animação, a conferir na documentação da engine. Experimento 62. Fonte: https://x.com/mikewty/status/2138625867571962048
- **Efeitos por código.** Agentes escrevem bem efeitos procedurais em GLSL ou no shader da engine; dá para pedir um conjunto e escolher.
- **O efeito também ilumina.** O flash de uma explosão deve acender o que está perto: chão, água, a parte de baixo de quem passa.
- **Efeitos verticais em sprites** (poeira de pouso, vento de decolagem) vão como animações separadas, por cima do personagem.

## Conferência

- Em tons de cinza, o ponto mais claro do quadro está no impacto?
- O efeito mais importante da cena é também o maior e mais saturado?
- O pico acontece cedo e a dissipação é curta?
- Em combate cheio, ainda dá para ler quem acertou quem?
- O custo de quadro com vários efeitos simultâneos está dentro do orçamento?
- O efeito de passada nasce no quadro em que o pé toca o chão, e continua casado quando a velocidade muda?
