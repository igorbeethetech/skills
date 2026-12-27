# Personagem e animação

Sumário: 1 criar e preparar · 2 escolher o método · 3 o que faz um movimento convencer · 4 vídeo de referência com esqueleto · 5 medir · 6 no jogo · 7 problemas comuns

## 1. Criar e preparar o personagem

**Pedido ao gerador:** corpo inteiro, pose A simétrica (braços a cerca de 40° do corpo), mãos vazias, dedos separados, pernas afastadas, olhar à frente, sem arma, escudo, capa ou base. Proporção em cabeças de altura. O que balança (capa, bolsa) entra depois, como peça separada.

**GLB comprimido:** arquivos de gerador costumam vir com meshopt, que nem toda ferramenta abre. Descomprima com `npx @gltf-transform/cli copy entrada.glb saida.glb`.

**Rig:** automático bípede (padrão Mixamo ou o da engine) e conferência manual:

- cotovelo, joelho, ombro e quadril dobrados a 90° sem afundar;
- dedos fechando no diâmetro real do cabo;
- saia e coxas em malhas ou pesos separados, para a perna não furar o pano;
- cabelo e barba sem peso do tronco (geradores costumam grudar);
- ossos extras para cabelo, saia e capa;
- pontos de encaixe nomeados: mão direita, mão esquerda, costas, cinto.

Dimensões e nomes de ossos ficam estáveis a partir daqui. Cada mudança refaz todos os clipes.

## 2. Escolher o método

| Situação | Método |
|---|---|
| Locomoção humana comum | Biblioteca com licença compatível, retarget e ajuste |
| Movimento próprio, bem visível de lado | Vídeo de referência com esqueleto (seção 4) |
| Golpe com alcance e tempo exatos | Poses-chave por script, com IK |
| Corpo inteiro, realista, profundidade | Captura por vídeo de uma pessoa (com permissão) ou mocap |
| Bicho | Biblioteca ou poses-chave; confira a ordem das patas |

Pedir "anime andando" sem referência nem medida é o caminho que mais falha: a IA escreve ângulos plausíveis que, juntos, não têm peso.

## 3. O que faz um movimento convencer

**Andar e correr:** calcanhar bate, joelho cede, ponta empurra. Quadril e ombros giram ao contrário. O corpo desce no contato e sobe na passagem. Cabeça quase estável.

**Golpe:** preparo (corpo gira ao contrário) → impacto (passo, quadril e braço juntos) → continuação (a arma passa do ponto) → volta à pose de combate. Todo golpe começa e termina na mesma pose base, para emendar em qualquer outro.

**Virar e parar:** cabeça antes do corpo; parar leva um ou dois passos; na meia-volta um pé freia.

**Secundário:** capa, cabelo e saia atrasam e assentam.

Trabalhe com **alvos no espaço** para mãos e pés (IK), e não com ângulo por osso.

## 4. Vídeo de referência com esqueleto

A ideia: um modelo de vídeo sabe como um corpo se move, mas entrega pixels. Desenhando os **ossos coloridos sobre o personagem antes** de gerar o vídeo, cada quadro passa a mostrar onde estão as juntas, e o movimento volta para o rig.

**Estado:** experimental. O caminho de ida e volta foi conferido com renders comprimidos em vídeo: num boneco de teste, erro médio de até 2,5° por osso; num personagem de gerador com rig Mixamo, pose visualmente equivalente. **Com vídeo gerado por IA, valide no piloto**: o esqueleto pode derreter, trocar de cor ou descolar do corpo.

### Passo a passo

1. **Pose inicial.** Coloque o personagem numa pose do próprio movimento (contato do passo, por exemplo), não em T.
2. **Imagem com ossos reais.** Fica exata e não custa crédito:
   ```
   blender -b -P scripts/rig_reference.py -- heroi.glb --out ref/andar.png --view side --action andar --frame 1
   ```
   Os ossos principais e o lado para onde ele olha são detectados pelos nomes e pelas coxas; nomes fora do comum pedem `--map`. Uma cor por osso. O corpo sai em cinza para a roupa não se confundir com os ossos. Sem rig ainda? Um editor de imagem por IA pode desenhar o esqueleto; nesse caso, confira junta por junta e use as cores de `rig_common.py`.
3. **Vídeo**, de imagem para vídeo, 3 a 5 segundos. Pedido:
   ```
   The character performs a [walk cycle / sword swing] in place, seen strictly from the side.
   Locked camera, no zoom, no pan, plain background. The colored skeleton lines stay attached to the same
   joints in every frame, keep their exact colors, and never disappear. No motion blur. Constant speed.
   ```
   - Modelo que aceita **quadro final**: use a mesma imagem no começo e no fim para fechar o ciclo.
   - Modelo que aceita **quadros intermediários**: dê as poses-chave (contato, passagem, contato oposto). `--frames` gera a sequência.
   - Comece pelo modelo mais barato; suba quando o movimento estiver certo.
   - Consulte parâmetros e preço na hora. Em dezembro de 2026, na fal, o Kling 4 aceitava quadro final e intermediários, e o Muse Video 2 só o inicial.
4. **Aprovação do vídeo** pela pessoa, antes de seguir.
5. **Extração:**
   ```
   python scripts/extract_poses.py andar.mp4 --out andar.json --overlay conferencia.mp4
   ```
   Abra `conferencia.mp4`: as linhas brancas precisam seguir os ossos. O script avisa quando um osso é pouco confiável. Em andar e correr, `--mirror-weak` copia o braço de trás do outro lado, com meio ciclo de atraso. Em golpe, use outra vista ou corrija à mão.
6. **Aplicação:**
   ```
   blender -b -P scripts/apply_poses.py -- heroi.glb andar.json --ref ref/andar.json --out andar.glb --name andar --loop
   ```
7. **Acabamento**, que o vídeo não dá: subida e descida do quadril, profundidade (olhe de frente e em 3/4), pé preso no chão com IK, dedos, tecido.
8. **Medida e comparação** (seção 5), lado a lado com o vídeo.

### Limites

- Uma vista não informa profundidade. Golpe que cruza o corpo pede segunda referência, de frente.
- O braço de trás some atrás do tronco; é o osso que mais erra.
- Clipe que avança pelo cenário encolhe o personagem no quadro. Use movimento no lugar.
- Referência inspira peso e tempo. Alcance e momento do impacto vêm das regras do jogo.

## 5. Medir

```
python scripts/motion_metrics.py heroi.glb --speed 1.4
```

| Medida | O que olhar |
|---|---|
| SALTO | Maior giro entre dois quadros. Comece com limite de 28° a 60 fps; golpe rápido pode passar, com motivo |
| LOOP | Perto de 0° em clipe que repete |
| PÉ | O apoio recua em velocidade constante e igual à do personagem no jogo |
| Arma no cabo | Distância da segunda mão até a haste: poucos centímetros |
| Encontro | Distância entre arma e defesa no impacto |

Meça também **dentro do jogo**: as misturas entre clipes criam estalos que o arquivo não tem. Use passo de tempo fixo; máquina lenta parece defeito de animação.

Para revisar, monte folhas com 6 a 8 instantes por clipe, de lado, de frente e na câmera do jogo.

## 6. No jogo

- Escolha a passada pela velocidade real: andar, apressar, correr.
- Ajuste ritmo pela velocidade de reprodução. Reiniciar o clipe a cada quadro trava tudo.
- Mistura curta (0,1 a 0,2 s) e pés sincronizados entre andar e correr.
- O impacto vem dos dados do golpe; o clipe se ajusta a ele.
- Longe da câmera, anime com menos frequência.

## 7. Problemas comuns

| Sintoma | Causa provável |
|---|---|
| Movimento "travado" | Clipe reiniciado a cada quadro, mistura zero, curva linear |
| Patina | Velocidade do clipe diferente da do personagem |
| Flutua | Quadril sem subida e descida, sem tempo de peso |
| Estala uma vez por ciclo | Começo e fim diferentes, ou quadro final repetido |
| Osso dá volta completa | Quatérnio trocou de sinal |
| Golpe fraco | Só o braço mexe; falta preparo e quadril |
| Arma atravessa a mão | Origem da arma ou punho aberto demais |
| Joelho para trás | Falta polo no IK |
