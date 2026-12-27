# Desempenho

## Meta

Escreva antes: "60 fps em 1080p, na cena mais cheia, na máquina mínima". Um quadro tem 16,7 ms a 60 fps e 33,3 ms a 30. Fale em **ms**: de 60 para 50 fps são 3,3 ms; de 120 para 100, 1,7.

## Medir direito

1. Cena de estresse fixa: lugar mais pesado, máximo de personagens, efeitos ligados.
2. Versão exportada ou de release, resolução real, na tomada, sem navegador nem outro jogo aberto.
3. Descarte o aquecimento. Grave um minuto; em notebook sem ventoinha ou celular, também dez minutos.
4. Olhe mediana **e** os 2% piores: engasgo incomoda mais que média baixa.
   ```
   python scripts/frame_stats.py nova.txt --base antiga.txt
   ```
5. Alterne A, B, A, B. Uma rodada só não prova nada.
6. Limite de quadros e sincronia vertical escondem folga: desligue para comparar.
7. Janela escondida pode ser freada pelo sistema.

## Quem é o culpado

Baixe a resolução interna pela metade. Melhorou muito: é a **placa** (pixels). Não mudou: é o **processador** ou número de desenhos. Engasgo isolado: carregamento, compilação de shader ou coleta de memória.

## Ganhos, do mais comum ao mais raro

**Placa**
- Sombra: menos luzes com sombra, distância menor, malha simples só para projetar.
- Folhagem e transparência sobreposta.
- Efeitos de tela: oclusão e reflexo juntos custaram 8 ms num caso real.
- Resolução interna dinâmica, com interface em resolução cheia.

**Desenhos**
- Instanciar o que repete; juntar o que não se move; compartilhar material.
- Níveis de detalhe e distância máxima.

**Processador**
- Listas montadas uma vez por passo, não por criatura.
- Lógica e animação de quem está longe com menos frequência.
- Minimapa e interface só quando mudam.

**Engasgo**
- Carregar armas, efeitos e shaders na abertura.
- Reaproveitar objetos em vez de criar e destruir.
- Guardar material pronto: recriar a cada uso custou dezenas de ms.

Uma mudança por vez, com medida e foto igual antes e depois. Anote também o que **não** ajudou.

## Opções para o jogador

Escala de resolução, sombras, folhagem, efeitos, limite de fps, tela cheia. Predefinições baixo, médio e alto, e escolha automática na primeira abertura.

Teste na pior máquina que você promete atender. Computador forte do desenvolvedor não representa o público.
