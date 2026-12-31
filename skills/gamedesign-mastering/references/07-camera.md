# Câmera

Câmera fixa é uma escolha legítima. O primeiro erro da lista de John Nesky (Journey) é usar câmera dinâmica quando outra abordagem resolveria: câmera dinâmica em terceira pessoa é a mais difícil de projetar. Fontes: resumo da palestra de Nesky (16 dos 50 erros), GMTK, Kevin Ngo, geodraws.

## Seguir o jogador

Quatro frentes:

- **Lookahead:** mostrar mais do lado para onde o jogador vai.
- **Zona morta:** uma janela em que o jogador se move sem a câmera mexer.
- **Amortecimento:** a câmera chega ao alvo suavemente (prefira mola a interpolação linear).
- **Limite do amortecimento:** se a câmera suaviza tanto que o jogador chega à borda ou sai da tela, está lenta demais (erro apontado nos cartões do Artun, em `06-game-feel.md`).
- **Enquadramento:** onde o jogador fica na tela e o que mais precisa aparecer.

## Top-down e isométrico

- Zona morta pequena: a área em volta do jogador precisa ficar visível.
- Tremor baseado em "trauma" (intenso, curto, decaindo rápido), com opção de desligar.
- Campo de visão baixo: FOV alto em câmera de cima deforma as bordas.
- Objetos na frente do jogador ficam translúcidos ou recortados.

## Terceira pessoa: erros comuns e correções

| Erro | Correção |
|---|---|
| Câmera e level design não conversam | Preparar a câmera para as situações comuns do nível |
| Distância padrão quebra a linha de visão | Encurtar até caber no nível |
| Obstáculo vem de lado | Detectar cedo com raycasts em leque ("whiskers") e desviar |
| Câmera desvia enquanto o jogador gira para o obstáculo | A intenção do jogador vence o desvio |
| Forças independentes disputam a câmera | Organizar por grau de liberdade e priorizar por eixo |
| Colunas finas quebram a linha de visão | Marcar esses obstáculos para os whiskers ignorarem |
| Morro tratado como parede | Subir por cima, checando o ângulo da normal |
| Oclusão vem de trás | Puxar a câmera para a frente |
| Plano de corte próximo atravessa o avatar | Deixar folga entre o modelo e o raio de colisão, ou esmaecer o avatar |
| Mesma distância e mesmo FOV em todo ângulo | Derivar distância e FOV do pitch, para que mudem juntos |

## Dirigir o olhar

- **Destaque antes do evento.** Para acompanhar dois elementos de uma vez, um brilho destaca um deles logo antes de o outro agir. O olho já está no lugar certo quando a ação acontece.
- **Profundidade de campo:** um plano nítido, o resto suave. A engine decide o que borrar pelo mapa de profundidade.
- **Tremor e flash por último.** Entram quando o resto já está bom.

## Prévia e final com a mesma câmera

Defina a câmera na ferramenta de prévia (por exemplo, no Blender) e use a mesma na cena final. O enquadramento aprovado é o que vai para o jogo.

## Ferramentas

- Godot 4: o addon Phantom Camera, inspirado no Cinemachine, faz tween entre câmeras 2D e 3D e tem visor de prévia.
- Unity: Cinemachine com Timeline.
- Blender: há addon de tremor de câmera na mão para a prévia.

## Conferência

- A câmera atravessa ou encosta em alguma parede no percurso normal?
- O jogador vê para onde está indo?
- Há tranco ao trocar de câmera?
- Dá para desligar o tremor?
