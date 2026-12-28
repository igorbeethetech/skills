# Animação

Há duas rotas, e as duas terminam em verificação por números: clipes escritos como código sobre a pose de repouso, ou movimento copiado de um vídeo de referência. Fontes: Kensei, condz, RevStudio, Kevin Ngo, LayrKits, David Rosen.

## Rota A: clipes por código

- **Uma pose de repouso.** Guarde a pose de repouso do esqueleto; todo clipe parte dela. Escreva o clipe no esqueleto em que ele vai tocar: clipe copiado de um rig com outra pose de repouso quebra as pernas.
- **Limites declarados.** Joelho e cotovelo dobram para um lado só; punho até 60 graus; coluna até 30 graus por osso; cabeça até 70 para cada lado.
- **Loops.** Idle de 2 s com respiração e pequeno deslocamento de peso. Caminhada de exatamente dois passos em 1 s, a 30 fps, pés presos por IK enquanto apoiados, quadril oscilando 2 cm, último quadro igual ao primeiro.
- **Golpes.** Poses-chave como ângulos de junta: guarda, preparação, golpe, continuação, guarda. Renderize as poses-chave e aprove antes de pedir os quadros intermediários.
- **Naturalidade.** Peça defasagem entre esquerda e direita, entrada e saída suaves, continuação em coluna e cabeça.
- **Folha de contato por clipe**, lado e frente, e correção de mãos atravessando o corpo em até três rodadas.
- **Camada de tronco.** Na engine, clipes de mira rodam numa camada só da parte de cima, e as pernas seguem andando.

Para quadrúpedes: cada pata apoiada enquanto o corpo passa por cima dela, erguida em arco e pousada; quadril e peito oscilando um contra o outro; cabeça estável; cauda como onda atrasada.

## Rota B: vídeo de referência

1. **Imagem do personagem como primeiro quadro.** Uma variante pinta o esqueleto por cima do personagem antes de gerar o vídeo, para o movimento de cada osso ficar legível.
2. **Vídeo do movimento.** Autores relatam: Seedance 2.5 deu a melhor referência; Grok serve quando o crédito pesa; Muse 2 é rápido (cerca de 2 minutos para cinco clipes), o que permite revisar e repetir várias vezes.
3. **O agente recria o movimento no rig**, em tempo real.
4. **Lado a lado com o vídeo.** Aponte partes específicas para corrigir. A qualidade não sai de primeira.

Também dá para filmar você mesmo fazendo o movimento e usar como referência.

### Primeiro quadro seguro

- Fundo verde chapado `#00FF00`, sem sombra, chão, gradiente ou adereço. O personagem não usa esse verde em nada.
- Corpo inteiro, arma, capa e cabelo visíveis, centralizados, com cerca de 40 a 50% da altura do quadro e nada nos 20 a 30% da borda. Modelos de vídeo animam mais largo do que a pose inicial sugere.
- Depois de gerar, confira se o fundo é mesmo o verde exato; se saiu gradiente, achate antes de animar.
- Para qualquer animação que não seja idle, gere antes uma pose de transição (um pequeno passo para fora do idle), não a pose mais extrema.

### Prompt de vídeo que não deriva

- Descreva a sequência exata: pequena troca de peso, erguer, pausa de antecipação, passo, golpe, continuação, volta à guarda. "Ataque rápido de espada" é vago demais.
- Câmera travada: sem zoom, pan, rotação, corte, tremor ou deslocamento. Personagem centralizado e do mesmo tamanho.
- Inclua só o que muda os pixels. Prompt longo dá ao modelo mais ideias para reinterpretar; para desenhos simples, prompt curto e literal.
- Caminhada no lugar. Em vista isométrica, não sugira deslocamento em profundidade e proíba giro para as direções vizinhas.
- Pulo, queda e pouso: gere o corpo limpo e faça poeira e vento como animações separadas. Efeito no nível do pé faz o personagem subir ou descer no quadro.
- Usar a mesma imagem como primeiro e último quadro às vezes devolve um vídeo parado.
- Se o fim não emenda com o idle, peça um ou alguns quadros-ponte ao modelo de imagem. Sai mais barato que refazer o vídeo.

## Poucas poses, resto procedural

Uma palestra clássica mostra um personagem responsivo com 13 keyframes no total e interpolação por código. Combina com as duas rotas: o vídeo ou o script dá as poses-chave, molas e IK dão o resto.

## Mãos e dedos: biblioteca pronta

Mão é onde a animação feita do zero mais denuncia. Ao pegar uma corda, o mínimo e o anelar chegam primeiro, os outros dedos fecham em sequência, o pulso cede quando vem o peso e a ordem de soltar também varia. Em vez de pedir isso ao agente, parta do Handcraft, do Kevin Ngo: 64 movimentos de mão a 60 fps, para a esquerda e a direita, licença MIT. Segundo o autor, a biblioteca foi feita por uma IA (Astra 6.3).

- **Camada de dedos.** Mantém o braço e o alcance do seu personagem e aplica só as faixas dos dedos, com camada opcional de pulso. Entradas: `library/hands.glb`, `blender/Handcraft.blend` e as máscaras de junta em `library/bindings.json`.
- **Interação completa.** Exporta um GLB das mãos de referência com o objeto. Peso e contato vêm gravados em faixas editáveis: os dedos apertam antes de levantar, o pulso cede e as pontas achatam no objeto. Clipes de duas mãos trazem as duas.
- **Como adaptar.** Aponte o agente para o repositório e peça que ajuste as animações ao esqueleto do seu personagem. Ajuste às medidas do personagem e do objeto antes de ligar física ao vivo.
- **Formatos.** glTF, Blender 5.2 e plugin para Unreal 5.9. A demonstração no navegador toca e exporta os clipes: https://kevintngo.github.io/handcraft/
- **Condição.** O esqueleto precisa ter ossos de dedo. Confira isso antes de qualquer outra coisa; sem eles, o caminho é a arma presa ao punho do guia de rig.

Repositório: https://github.com/kevintngo/handcraft

## Verificação por números

Para cada clipe, imprima:

- quanto o pé desliza enquanto está apoiado (cm);
- o vértice mais baixo (deve ficar acima do chão);
- a faixa de altura do quadril;
- a diferença entre o primeiro e o último quadro, nos loops.

Marque toda falha. Se a `game-dev-studio` estiver disponível, o `motion_metrics.py` dela mede estalos, fechamento de loop e pé deslizando num GLB.

## Exportação

- Exporte os clipes como faixas NLA. Num caso relatado, o exportador FBX do Blender 5 descartou as animações em silêncio até isso ser feito.
- Reimporte o arquivo numa cena vazia, toque todos os clipes e imprima contagem de ossos, triângulos e altura.
- Em malha com rig, deixe "Apply Transform" desligado e aplique as transformações na limpeza.
- No Unity, marque o loop na importação; o FBX não carrega isso.
- No Roblox: ossos com escala 1 e rotação 0, raiz na origem, sem peso de pele na raiz, até 4 ossos por vértice. Ponha um cubo de medida no arquivo e meça depois de importar, porque o importador pode mudar a escala do arquivo inteiro.

## Quando quebra

| Sintoma | Causa provável | Correção |
|---|---|---|
| Dedos duros, ou mão que não reage ao peso do objeto | Mão animada do zero, sem ordem de fechamento nem pulso cedendo | Camada de dedos do Handcraft sobre a animação do braço |
| Joelhos torcidos num clipe | Clipe veio de outra pose de repouso | Escrever o clipe no próprio esqueleto |
| Pé desliza | Pé sem IK ou velocidade do clipe diferente da do jogo | IK nos pés; medir deslize em cm |
| Loop dá tranco | Último quadro diferente do primeiro | Igualar quadros; medir a diferença |
| Cabeça aponta para o céu no salto | Inclinações de peito, pescoço e cabeça se somam | Pescoço compensa o peito |
| Clipes sumiram na engine | Exportação sem faixas NLA | Exportar como NLA e reimportar para conferir |
| Vídeo de referência anda pela tela | Prompt sem trava de câmera e de posição | Regras de prompt acima |
| Membro sai do quadro no vídeo | Pose inicial perto da borda | Primeiro quadro seguro |
