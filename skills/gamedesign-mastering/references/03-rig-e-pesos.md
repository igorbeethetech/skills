# Rig e pesos

Roupa que estica com o braço tem uma causa: o gerador entrega uma casca fundida (casaco soldado às pernas, mangas às mãos), e o peso automático não distingue roupa de corpo. Fonte principal: Kensei.

## Os quatro passos

1. **Separar a casca em partes.** Marque cada face como cabeça, tronco, braços, mãos, pernas e as peças de roupa. Use a cor da textura e a posição no corpo: só cor não basta, porque uma mancha escura do casaco marcada como cachecol segue o cachecol e abre um buraco nas costas. Onde duas partes só se tocam, separe a aresta. Confira com um render de uma cor por parte, frente e costas.

2. **Ler as juntas numa grade.** Render ortográfico, frente e lado, com grade de 5 cm e eixos rotulados. Escreva as juntas em metros num JSON e desenhe-as como pontos sobre o render. Confira os pontos antes de qualquer osso: ombro 3 cm alto demais estica a manga inteira.

3. **Pesos por regra, num script que roda de novo.** Vincule com peso automático e corrija em código:
   - tronco, gola, cachecol e casaco com peso zero em todo osso de braço;
   - o osso da cabeça só move cabeça e cabelo;
   - cada mão 100% no osso da mão;
   - cinto, bolsas e faixa 100% no quadril;
   - tecido comprido abaixo do quadril em dois ossos próprios (frente e trás), filhos do quadril;
   - no máximo 4 ossos por vértice, depois normalizar.

4. **Testar poses e medir o rasgo.** Braços a 90 graus, braços à frente a 60, um passo com cada perna, cabeça virada 60. Para cada pose, imprima a aresta mais esticada em relação ao repouso e os 10 piores vértices com o osso responsável. Corrija ali e rode de novo, até três rodadas.

Num exemplo publicado, com braços a 90 graus, a aresta mais esticada caiu de 40 para 16 vezes o tamanho de repouso com as regras.

Alternativas abertas ao rig automático pago (previsão de ossos e pesos por IA, e ossos com clipes prontos pelo navegador) estão em `14-modelos-e-ferramentas.md`. Entram como hipótese: compare com o teste de poses acima.

## Cuidados

- Nunca suavize pesos entre duas partes marcadas: o osso da mão vaza para o casaco e puxa um espinho. Suavize só em ombro, cotovelo e joelho, dentro de uma parte.
- Se o peso automático falhar numa malha com buracos, vincule uma cópia remalhada por voxel e transfira os pesos de volta.
- Mantenha giros de ombro perto do repouso: malha gerada não tem geometria sobrando na axila.
- As regras podem piorar outras costuras. No exemplo, a gola presa ao peito encostava na cabeça e o peso do quadril descia pelas coxas; essas costuras foram corrigidas vértice a vértice no passo 4.
- Nomes de osso do Mixamo (Hips, Spine, LeftArm) fazem o importador Humanoid do Unity mapear sozinho. Animais seguem os mesmos passos com as próprias juntas e entram como Generic.

## Quadrúpede

Não há biblioteca gratuita de clipes para gatos, então esqueleto e clipes saem de código. Um exemplo usou 28 ossos (coluna, pescoço, cabeça, mandíbula, orelhas, quatro pernas com patas, seis ossos de cauda) e IK nas pernas só durante o bake. Falha relatada: os bigodes ficaram para trás quando o gato andou, porque cerca de 180 vértices não tinham osso. Regra: todo vértice recebe ao menos o osso mais próximo.

## Arma na mão e armadura em partes

Um exemplo publicado: personagem cortado em 20 partes, com rig, e uma lança de 2,1 m atravessando o punho fechado sem quebrar dedos. A ponta veio do gerador; a haste e as tiras foram feitas em código. Arma e escudo ficam como filhos do osso da mão e do antebraço.

### Mãos e pés presos a um veículo ou aparelho

Relato do Whatever Fruit Studios (ciclista numa bicicleta, não testado aqui): prenda as mãos aos pontos de encaixe dos punhos e as solas aos pedais usando a orientação completa, isto é, a direção e também o eixo da dobradiça. A rotação pelo arco mais curto resolve só a direção e deixa o cotovelo e o punho torcidos. Ajuste a escala do veículo à altura do personagem antes de prender (o relato usou 0,92) e confira em renders de teste: mão fechada no punho e sola plana no pedal. Fonte: https://x.com/WhateverFruitSt/status/2137543754718331391

Ferramentas abertas citadas para isso (nenhuma testada por quem montou esta skill):

- Open3D e PyVista, para cortar, limpar e medir malha em Python;
- CadQuery e OpenSCAD, para escrever armas e escudos como código;
- UniRig, auto-rig aberto;
- Motion2MixamoRig, que copia uma pose de foto ou um movimento de vídeo para um personagem com rig.

## Movimento secundário

- No Blender, um addon de ossos com mola é o jeito barato de fazer capa balançar. Um personagem publicado ficou com 129 ossos, 78 só para a capa rasgada.
- No Godot 4.4 em diante, o nó SpringBoneSimulator3D, filho do Skeleton3D, faz uma cadeia de ossos balançar em tempo real (cabelo, tecido, cauda). Esqueleto ou ossos com escala quebram o comportamento: aplique a escala na limpeza.

### Amassar não é balançar

Relato do Nagi, a partir de um vídeo do desenvolvedor Halite com simulação por elementos finitos fora do tempo real (não testado aqui; números do relato): osso com mola resolve a parte macia que balança. Não resolve a parte que é apertada por uma mão, uma cadeira ou uma placa, fica chata e escapa para os lados. Para isso a deformação precisa devolver o volume.

No teste dele, duas esferas apertadas até metade da altura num simulador aberto de corpos moles em WebGPU: a sem correção perdeu cerca de 30% do volume e alargou só 4%; a que recebeu uma correção de volume por tetraedro, misturada a 95%, manteve 93% do volume e alargou 26%.

Dois tropeços que ele relata:

- **Malha oca engana a medida.** A esfera de exemplo era oca: apertar só fechava o vazio, e as duas versões pareciam iguais. Use uma malha preenchida por dentro.
- **Correção forte não para de tremer.** Com a correção a 95%, a esfera seguia oscilando dois segundos depois de solta. Aumentar o amortecimento da velocidade a cada passo (de 0,999 para 0,99 no relato) fez a altura voltar a 99%.

Antes de aplicar num personagem, passe a esfera e a placa pelos quatro pontos: fica chata, escapa para os lados, guarda o volume e volta. A fonte traz os repositórios usados e um prompt longo de modificação; não estão copiados aqui. Confira a licença e a origem dos modelos de exemplo antes de usar em produto. Fonte: https://x.com/nagi_aiwatch/status/2138225879490912367

## Quando quebra

| Sintoma | Causa provável | Correção |
|---|---|---|
| Roupa estica com o braço | Tronco e casaco com peso em osso de braço | Regras de peso do passo 3 |
| Espinho saindo do casaco | Peso suavizado entre partes | Suavizar só dentro de uma parte |
| Cabeça ou quadril rasga ao virar | Parte rígida encontra peso de outro osso na costura | Teste de poses, correção por vértice |
| Parte fica para trás ao andar | Vértices sem osso | Todo vértice recebe o osso mais próximo |
| Dedos atravessam a arma | Arma posta depois, sem prender | Arma como filha do osso da mão, punho fechado em volta |
| Cotovelo ou punho torcido ao segurar o guidão | Mão presa por rotação de arco mais curto | Prender com orientação completa: direção e eixo da dobradiça |
| Capa ou cabelo duro | Sem ossos próprios de tecido | Cadeia de ossos com mola |
| Parte macia afunda e some ao ser apertada, sem escapar para os lados | Deformação que não devolve o volume | Correção de volume na simulação, validada antes numa esfera maciça entre placas |
