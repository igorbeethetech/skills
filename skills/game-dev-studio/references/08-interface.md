# Interface

## Processo

1. Liste o que o jogador precisa saber **em cada momento**. O resto não vai para a tela.
2. Desenhe as três telas principais (explorar, ação, inventário) **sobre capturas reais do jogo**.
3. A pessoa escolhe fonte, cor e composição antes do código.
4. Programe em fatias, com opção de voltar à interface anterior.

## Composição

- **Estados:** explorar (quase nada), ação (vida, recurso, habilidades, alvo), grupo. Entra rápido, sai alguns segundos depois do último perigo.
- Centro livre. Peças nas bordas, sempre no mesmo lugar.
- Moldura só no que se clica ou compara. Texto solto usa sombra.
- Primeira sessão com tudo visível; depois, automático. Ofereça "sempre visível".
- Janela não muda de tamanho quando chega um aviso.
- PC pede interface compacta; botão grande lembra celular. No celular, alvo de toque grande e longe dos cantos cobertos pelos dedos.

## Visual

- **Materiais do mundo do jogo** (metal, papel, vidro, circuito), não um painel genérico.
- Uma cor de destaque. Uma cor só para perigo. Seleção diferente de raridade.
- Duas fontes: uma com personalidade para títulos grandes, outra legível para leitura. Confira licença e acentos. Teste nomes longos.
- Ícones com mesma luz, ângulo e margem. Em jogo 3D, renderize os próprios modelos.
- Informação crítica nunca só por cor: some forma, posição, texto ou claridade.
- Pixel, pintado e vetor na mesma tela brigam. Escolha um.

## Clareza

- O aviso responde: o que aconteceu, por quê, o que fazer.
- Botão que não funciona diz o motivo.
- Inventário mostra a **diferença** para o item em uso.
- Fabricação separa "dá para fazer agora", "falta algo" (e o quê) e o restante.
- Desfazer é melhor que "tem certeza?".

## Conferir sempre

- 1280x720, a resolução alvo e tela larga; no celular, com recorte.
- Idioma mais longo, número de seis dígitos, lista vazia, lista cheia.
- Só teclado e só controle: o foco nunca se perde ao abrir, fechar ou redesenhar.
- Troca de aparelho no meio do jogo muda os ícones de botão.
- Tempo de quadro com cada janela aberta. Desfoque de fundo custa caro: baixe a resolução do mundo atrás.
