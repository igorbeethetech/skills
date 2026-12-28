# Modelos 3D e personagens

A rota depende do objeto: código para o que se mede com régua, gerador para o que seria esculpido. Fonte principal: guia de 15 passos do Kensei; complementos de Rikard Lindström e rewind.

## Qual rota

| Objeto | Rota | Por quê |
|---|---|---|
| Armas, caixas, casas, veículos, móveis | Python no Blender | Medidas exatas, poucos triângulos, peças editáveis por número |
| Prédios e ruas inteiras | Um gerador com parâmetros e sementes | Imagem-para-3D devolve bases quase quadradas e textura ruidosa |
| Personagens e criaturas | Gerador a partir de folha de vistas | O agente copia mal forma orgânica: personagem por código sai como robô de brinquedo |
| Fios finos, textos, logos | Código | Geradores costumam descartar essas partes |

## Props por código

1. **Referência que dá para medir.** Peça vistas ortográficas (lado, frente, topo), mesma escala, fundo branco, cores chapadas, sem sombra, nada cortado. Folha em perspectiva faz as peças flutuarem.
2. **Números primeiro.** Peça uma lista de peças em JSON: início e fim ao longo do comprimento, altura, largura, cor e a qual peça se liga. Confira a lista: um número errado aqui custa uma linha; depois de modelar, custa refazer.
3. **Regras fixas no arquivo do projeto.** Unidade, origem, orçamento de triângulos, número máximo de materiais, chanfro, renders ortográficos lado a lado com a referência, teto de três rodadas.
4. **Uma peça por pedido, em sessão nova.** Um pedido do prop inteiro re-renderiza tudo a cada correção e enche o contexto.
5. **Conferir a montagem.** Imprimir o vão entre cada peça e a que ela se liga (deve ser zero), o total de triângulos e o tamanho total contra a lista.

Para prédios, peça um gerador: uma função por tipo, com largura, profundidade, andares, telhado e cor como parâmetros, e várias sementes.

## Personagens por gerador

**A folha**

- Frente, lado direito e costas, ortográficas, mesma altura, pose em A, braços afastados, pernas separadas.
- Mãos vazias. O que estiver na mão se funde a ela. Adereços vão em folha própria.
- Fundo cinza claro, luz chapada, sem sombra, cor de cada peça de roupa nomeada.
- Só vistas verdadeiras. Ferramentas de imagem costumam espelhar um lado a partir do outro, e uma alça troca de lado.

**A geração**

- Cada vista no encaixe do lado que mostra. Vista no encaixe errado pode gerar um segundo rosto na nuca.
- Mande a vista de costas. Só com a frente, o gerador inventa cauda ou membro extra.
- Confira as vistas antes de enviar: vista errada é geração paga de novo.
- Pule a textura em personagens de fundo que serão pintados chapado na engine.

## Limpeza antes de qualquer osso

1. Virar para o eixo da engine, pés no zero, altura real, aplicar transformações.
2. Fundir vértices por distância. Vértices duplicados na costura recebem pesos diferentes e rasgam em movimento.
3. Recalcular normais; listar faces invertidas, buracos e normais de comprimento zero.
4. Decimar uma cópia para o orçamento, manter UVs, assar cor e normal map do original nela.
5. Renderizar frente, lado e costas com grade de 5 cm.

Orçamentos relatados: até 20 mil triângulos por malha no Roblox, 40 a 70 mil para herói no Unity, 3 mil para multidão. Faça a cópia de multidão: num teste, 238 modelos completos na tela rodaram a 9 fps.

## Custos relatados (confira antes de prometer)

No Tripo, em novembro de 2026: geometria multivista de 20 a 30 créditos, textura de 10 a 30, cerca de 60 créditos (US$ 0,60) com textura detalhada. Retopologia e auto-rig são cobrados à parte e podem ser feitos no Blender. Alternativa local: Hunyuan3D numa placa de vídeo, com rostos mais moles e mãos fundidas ao que seguram; a licença dele exclui algumas regiões.

## Atalho para objetos simples

Peça ao modelo de imagem textura, profundidade e normais de quatro ângulos numa só imagem e reconstrua a malha por código. Serve para props simples e como ponto de partida; falha em geometria complexa.

## Montagem de personagem em partes

Para armadura e arma, corte o modelo em partes (bibliotecas de malha em Python fazem cortes por plano), faça a ponta da lança no gerador e a haste e as tiras em código. Detalhes em `03-rig-e-pesos.md`.

## Quando quebra

| Sintoma | Causa provável | Correção |
|---|---|---|
| Peças do prop flutuam | Folha em perspectiva | Vistas ortográficas e lista de números |
| Sessão estoura num prop | Pedido do prop inteiro | Uma peça por pedido, renders pequenos |
| Segundo rosto na nuca | Vista no encaixe errado | Cada vista no seu encaixe |
| Cauda ou membro extra | Gerador só viu a frente | Enviar a vista de costas |
| Adereço fundido na mão | Mão ocupada na folha | Mãos vazias, adereço em folha própria |
| Discos brancos ou triângulos pretos | Normais de comprimento zero | Recalcular normais na limpeza |
| Fios, textos e logos sumiram | Gerador descarta detalhe fino | Fazer em código |
| Botas apontando para trás | Pé invertido no modelo | Girar o pé 180 graus antes do rig |
