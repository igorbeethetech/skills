# Cutscenes

Cutscene é cara e tira o controle do jogador. Entra onde o gameplay não dá conta e nunca no meio da ação. Fontes: livros e artigos de design (lidos por trecho), guia de cinemáticas da Epic, rewind, After The Wind, Kevin Ngo.

## Quando usar

- Para emoção e para contato físico que fica desajeitado em jogo.
- Como recompensa, ritmo e ambientação, não só para explicar história.
- Para mostrar como fazer algo, quando mostrar ensina melhor que texto.
- Onde os dados indicam queda de engajamento.

## Quando não usar

- No meio do gameplay, interrompendo o jogador.
- Para fazer acontecer em vídeo tudo o que importa na história.
- Em diálogo que poderia deixar o jogador andar, ou ao menos mexer a câmera.

## Emendar com o jogo

- **Camera blend:** a costura entre a cutscene e a câmera de jogo deve ser imperceptível.
- **Receita simples:** a câmera da cutscene nasce no transform da câmera do jogador e é interpolada, quadro a quadro, até a câmera-alvo. Na volta, o inverso.
- **Skip desde o início:** uma animação de "pular" que restaura câmera e ajustes de gameplay, chamada no fim normal e quando o jogador aperta para pular. Assim o jogo nunca fica preso num estado de cutscene.
- **Planeje antes:** storyboard ou animatic (planos rascunhados, personagens sem animação, fala provisória) antes de produzir.

## Com IA

- **Voos de câmera pelo agente.** O agente roteiriza as câmeras, grava as cenas dentro da engine e corta imagem e som com ffmpeg. Serve para trailer e para cutscene em tempo real.
- **Vídeo gerado como referência, não como produto.** Tocar um vídeo gerado dentro do jogo tende a destoar. Use-o como animatic e recrie na engine.
- **Vídeo convertido em 3D (experimental e pesado).** Um desenvolvedor gera um vídeo de anime, separa o personagem quadro a quadro com um modelo de visão, ajusta uma nuvem de gaussianas 3D a cada pose e toca a sequência na engine como quadros, em "twos" e "threes" a 24 fps. O próprio autor diz que é pesado e exagerado na engenharia.

## Animação e som dentro da cena

- **Ação sobreposta:** cabeça lidera, gola segue, cabo continua balançando.
- **Silêncio como efeito:** a trilha segue a ação, e o instante em que a música some marca o momento.
- **Vozes tratadas:** uma voz desacelerada e sem agudos vira som abafado ou subaquático.

## Conferência

- A cena entra e sai sem tranco?
- Pular a qualquer momento devolve o jogo a um estado jogável?
- O jogador perderia algo essencial se pulasse?
- A cena dura o mínimo necessário?
