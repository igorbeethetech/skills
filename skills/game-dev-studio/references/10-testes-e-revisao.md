# Testes, revisão e playtest

## Camadas

| Camada | Pega | Quando roda |
|---|---|---|
| Unidade (regras puras, sem janela) | Conta errada, dado inválido | A cada mudança |
| Integração (o jogo real joga um roteiro) | Sistemas que não conversam | A cada fatia |
| Etapa isolada | A área em trabalho, rápido | Durante o trabalho |
| Vários processos | Rede, entrada no meio | Quando toca em estado compartilhado |
| Captura por cenário | Visual, texto cortado | Toda mudança visível |
| Medidas | Animação e quadro | Arte, animação, efeito |
| Pessoa jogando | Diversão, clareza | Fim de cada fatia |

- Descubra os testes automaticamente. Lista escrita à mão esquece casos.
- Todo defeito corrigido ganha teste que falhava antes.
- Teste que falha às vezes é defeito, no jogo ou no teste. Investigue ou registre; não repita até passar e chame de verde.
- Espere **condição**, não tempo fixo.
- Use pasta de save separada.

## Capturas

Cenário com nome, posição, hora, semente e câmera fixas: a mesma foto antes e depois. Cubra dia, noite, clima, multidão, tela pequena e segundo idioma. Junte com `scripts/contact_sheet.py`. **Olhe a imagem**: código sem erro não prova que o visual está certo.

## Revisão dura

Entregue ao revisor: objetivo, estilo aprovado, folha de contato, close e câmera do jogo. Peça veredito por item: **bloqueia**, **ressalva** ou **aprovado**, com o que mudar.

Lista para arte:

- [ ] Reconheço em meio segundo, na câmera do jogo?
- [ ] Parece da mesma família das outras?
- [ ] Escala certa ao lado do personagem?
- [ ] Algo flutua, atravessa ou está pela metade?
- [ ] Funciona de noite e sobre o chão mais parecido?
- [ ] O detalhe caro aparece, ou só pesa?

Lista para animação:

- [ ] Dá para sentir o peso?
- [ ] Mesma mão do começo ao fim?
- [ ] O pé de apoio fica parado?
- [ ] Emenda sem estalo com parado, andar e golpe?
- [ ] O preparo avisa o que vem?

Depois de corrigir, registre se houve **nova** revisão ou só conferência própria. Limite a duas ou três rodadas e anote as ressalvas aceitas.

## Jogar como jogador

Percorra cada etapa e responda: quanto tempo levou, travou, deu erro, ficou claro o que fazer, foi divertido, alguém desistiria aqui?

## Pedir validação

```
| # | Faça | Deve acontecer |
|---|---|---|
| 1 | Aperte espaço quando a arma descer | "Esquivou!", nenhum dano |
```

Com o comando que abre direto no ponto e, no máximo, dez linhas.

## Playtest com outras pessoas

- Não explique nem ajude. Anote onde param, o que tentam e o que dizem.
- Cinco pessoas já mostram os problemas grandes.
- Pergunte "o que você achou que ia acontecer?" em vez de "gostou?".
- Separe o **sintoma** (real) da **solução** sugerida (talvez errada).
- Registre: visto, causa, o que mudou, pendente.
- Telemetria só com consentimento e sem dado pessoal.
