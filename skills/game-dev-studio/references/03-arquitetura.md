# Arquitetura

Serve para qualquer engine. Comandos e nomes próprios estão nos guias `engine-*.md`.

## Camadas

```
dados (itens, golpes, inimigos, textos)
   -> regras puras (sem cena, sem tela)      <- testes de unidade
      -> simulação no servidor/host          <- testes de integração
         -> desenho, som, interface          <- capturas e medidas
```

- **Regra pura:** entra estado e intenção, sai novo estado. Sem relógio do sistema, sem sorteio solto: passe tempo e semente.
- **O desenho só lê.** Se a animação decide o dano, trocar a animação muda o equilíbrio. Tempo de golpe fica em dados; a animação acompanha.
- **Sistema novo, componente novo.** Arquivo de jogador que passa de mil linhas já pede divisão.
- **Eventos nomeados** entre sistemas, em vez de um conhecer o outro.

## Dados

Balanceamento em arquivo de dados, gerado ou validado por script. O teste confere: id repetido, receita impossível, texto faltando, item sem ícone. Em atlas e listas referenciadas por índice, acrescente só no fim.

## Textos

Chaves desde o primeiro dia, nunca texto solto no código. Dois idiomas cedo revelam caixa pequena demais. Nome em minúscula no meio da frase, plural e gênero precisam de regra.

## Save

- Número de versão, migração testada com save **antigo de verdade** e cópias automáticas dos últimos.
- Grave em arquivo temporário e troque no fim, para queda de energia não corromper.
- Teste roda em pasta separada: nunca toque no save da pessoa.

## Multiplayer

Decida no começo; adaptar depois custa quase um jogo novo.

- **O servidor (ou host) manda**, inclusive no solo. O cliente envia intenção; o servidor confere distância, tempo, custo e recarga.
- Quem apertou vê a animação na hora; o efeito espera a confirmação.
- Quem entra no meio precisa receber o estado atual, não só os próximos eventos.
- Teste com vários processos na mesma máquina e, depois, com atraso e perda simulados. Máquinas e redes diferentes continuam sendo um teste à parte.
- Competitivo ou com dinheiro real exige servidor dedicado: host é jogador e pode trapacear.

## Caminhos e física

Quem encosta num obstáculo pode cair em célula bloqueada. Comece a rota na célula livre mais próxima e detecte falta de avanço (por exemplo, 0,6 s). Teste com centenas de posições geradas, não com três escolhidas.

## Modos de desenvolvimento que se pagam

Peça cedo, em qualquer engine:

| Modo | Para quê |
|---|---|
| Jogar sozinho (roteiro automático) | Integração |
| Abrir num cenário e salvar foto | Revisão visual repetível |
| Arena | Sentir combate e movimento em segundos |
| Medir quadro | Desempenho comparável |
| Vários processos | Rede |
| Acelerar o tempo | Jogos longos |

Deixe esses modos fora da versão publicada.
