# Áudio

Som é o acabamento mais barato e o primeiro que falta. Ponha som provisório já no protótipo.

## Prioridade

1. Ações do jogador (passo, golpe, coleta, clique).
2. Avisos de perigo: únicos, reconhecíveis sem olhar, com variação por distância.
3. Ambiência do lugar.
4. Música.

## Música

- Defina uma **família de instrumentos** para o jogo todo e o que é proibido.
- Peça instrumental, com andamento e clima. Gere duas versões e escolha **ouvindo dentro do jogo**.
- Troque com transição e deixe silêncio entre faixas: loop de um minuto cansa.

## Preparo

```
python scripts/audio_loop.py musica.mp3 musica.ogg --loop 3
python scripts/audio_loop.py golpe.wav golpe.ogg
```

Ponto de partida: -16 LUFS. Ajuste as categorias na mixagem do jogo. Originais ficam fora da pasta importada.

## No jogo

- Três a cinco variações para som repetido, com pequena mudança de altura.
- Limite de vozes por som: vinte inimigos não tocam vinte gritos.
- Volume por categoria (música, efeitos, ambiente, voz) nas opções.
- Rio, fogo e máquina: volume pela distância.
- Abaixe a música em fala ou aviso crítico.
- Navegador e celular só liberam áudio após o primeiro toque.

## Direitos

Guarde origem, data, plano e licença de cada arquivo. Vários geradores só liberam uso comercial em plano pago. Não clone voz de pessoa real sem autorização. Alguns serviços de música geram faixas que o detector de plataformas de vídeo marca: avise quem for transmitir o jogo.
