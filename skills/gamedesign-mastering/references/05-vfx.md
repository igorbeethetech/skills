# VFX: onde, quando e como

O tamanho do efeito acompanha o peso da ação no jogo: golpe básico pequeno, habilidade decisiva grande. É a regra central do guia de estilo de VFX de League of Legends (lido por um resumo de dez dicas). Outras fontes: geodraws, Kevin Ngo.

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
- **Efeitos por código.** Agentes escrevem bem efeitos procedurais em GLSL ou no shader da engine; dá para pedir um conjunto e escolher.
- **O efeito também ilumina.** O flash de uma explosão deve acender o que está perto: chão, água, a parte de baixo de quem passa.
- **Efeitos verticais em sprites** (poeira de pouso, vento de decolagem) vão como animações separadas, por cima do personagem.

## Conferência

- Em tons de cinza, o ponto mais claro do quadro está no impacto?
- O efeito mais importante da cena é também o maior e mais saturado?
- O pico acontece cedo e a dissipação é curta?
- Em combate cheio, ainda dá para ler quem acertou quem?
- O custo de quadro com vários efeitos simultâneos está dentro do orçamento?
