# Áudio

Nos fluxos estudados, o áudio é uma etapa barata e tardia, com uma ferramenta por função. Este é o guia mais raso da skill: faltam fontes boas sobre mixagem, prioridade entre sons e áudio reativo. Fontes: rewind, Kevin Ngo, condz, Artun.

## Uma ferramenta por função

- **Música:** gerador de música (os autores citam o Suno).
- **Efeitos e vozes:** gerador de áudio (os autores citam o ElevenLabs, direto ou por um agregador como a fal).

## Tratamento

- **Voz abafada ou subaquática:** desacelere e filtre os agudos.
- **Rádio:** vozes geradas com filtro de banda e ruído leve.

## Som como direção

- **A trilha segue a ação.** Mudanças de intensidade acompanham o que acontece na tela.
- **Silêncio como efeito.** O instante em que a música some marca o momento mais que qualquer acorde.

## Som pintado

Um espectrograma é a figura de um som: o tempo corre da esquerda para a direita e a altura, de baixo para cima. Descreva cada som como formas (uma linha fina subindo, um risco vertical brilhante, faíscas espalhadas), peça a imagem a um modelo de imagem e converta em áudio com um script. Serve para efeitos curtos e estilizados; relato de um único projeto.

## Variação, volume e navegador

Do mesmo artigo do condz sobre game feel, que resume uma skill aberta de áudio (não testado aqui):

- **Variação.** Para passo, golpe e clique, use várias gravações do mesmo som e mude um pouco o tom e o volume a cada vez. Assim o passo não soa sempre igual.
- **Alvo de volume.** Perto de -18 LUFS para celular e -24 LUFS para console e PC.
- **Música que muda no combate.** A trilha troca de estado com a ação, em vez de tocar igual o tempo todo.
- **Jogo de navegador.** Teste o primeiro som depois de um clique e depois de trocar de aba. São os dois momentos em que o áudio costuma sumir.

Fonte: https://x.com/condzxyz/status/2138294800382136345

## Som em camadas

Dos cartões de game feel do Artun (não testado aqui):

- **Três camadas tocadas juntas.** Um estalo agudo, que marca o primeiro quadro; um corpo, que diz o que é o som; e um grave, que diz o quanto pesa. Vale para golpes e explosões.
- **Tom sorteado.** Cerca de 5% de variação no tom a cada vez.
- **Música cede no golpe grande.** Baixe a trilha por um instante e devolva.
- **Erro comum.** Uma gravação só para tudo: o centésimo golpe soa igual ao primeiro.

Fonte: https://x.com/boilerplatedev/status/2138417351036985623

## Gerar o som já pensando no corte

Relato do Nagi sobre três jogos 3D de navegador publicados pela OpenAI (Razorline, Weightless e Afterlight), em que o modelo escreveu os pedidos para o gerador de som, ouviu o resultado e pediu de novo (lido o texto do Nagi, em japonês; o artigo oficial da OpenAI e os jogos não foram abertos; não testado aqui). Quatro ideias que não dependem do modelo usado:

- **Um segundo de silêncio como linha de corte.** Ao gerar chuva e trovão no mesmo arquivo, o pedido manda deixar um segundo sem som entre os dois. O corte cai no silêncio e a chuva sai limpa para tocar em loop.
- **Dizer onde está o microfone.** O motor do robô saiu quase mudo na primeira vez. O pedido seguinte pôs o microfone ao lado do motor e resolveu. Do som aprovado, 5 segundos foram recortados e ligados a dois ventiladores, com tom e volume acompanhando o empuxo.
- **Som que precisa parar sozinho nasce em arquivo separado.** A respiração ficou fora do arquivo de vento e chuva. Assim dá para prender o fôlego só na passagem pelo arco de pedra.
- **Tirar som antes do momento.** Numa música de 96 segundos, o trecho em que o som some foi casado com o instante em que a água cai. É o silêncio como efeito, da seção "Som como direção", com o ponto marcado na tela.

O teste que o Nagi propõe para qualquer jogo: vento, trovão e respiração em três arquivos; parar a respiração só na passagem estreita; baixar o vento meio segundo antes e meio segundo depois do trovão e comparar com a versão sem baixar. O critério dele: de olhos fechados, dá para dizer o que acabou de acontecer? Experimento 71. Fonte: https://x.com/nagi_aiwatch/status/2138851704422691093

## O que ainda falta estudar

- Mixagem e volume relativo entre música, efeitos e voz, além do alvo geral de volume acima.
- Prioridade: o que cala quando muitos sons tocam juntos.
- Áudio reativo ao gameplay.

Se a `game-dev-studio` estiver disponível, o guia de áudio e o `audio_loop.py` dela cobrem cortes, nivelamento e fechamento de loops.
