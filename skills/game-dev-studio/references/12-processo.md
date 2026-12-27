# Processo, agentes e custos

## Documento do tamanho da tarefa

| Tamanho | Documentos |
|---|---|
| Ajuste | Nenhum, ou uma linha no registro |
| Média | `CARD.md` + `RESULTADO.md` |
| Grande | `CARD`, `PLANO`, `DESIGN` (se visual), `EVIDENCIA`, `RESULTADO` |
| Sempre | `REGRAS-DO-PROJETO.md` e `DECISOES.md` |

No card, o pedido entra **como veio**. A interpretação fica no plano, e assim dá para ver onde as duas se separam.

`REGRAS-DO-PROJETO.md` vira o `CLAUDE.md` (ou `AGENTS.md`) do repositório: regras do dono, comandos, armadilhas e estado **curto**. Histórico vai para `docs/`. Quando uma decisão muda, corrija o documento antigo no mesmo dia: regra velha faz o próximo agente desfazer o trabalho.

## Decisões

`Data | Decisão | Por quê | O que ficou de fora`. Registre também as rejeições com as palavras da pessoa ("parece colado"): são as melhores regras de estilo.

## Várias sessões ao mesmo tempo

- Uma pasta por frente (`git worktree`), uma branch cada.
- O plano lista arquivos que a frente **não** toca.
- Combine quem junta primeiro. Juntar cedo e muitas vezes dói menos.
- Arquivo gerado (textos, atlas) se resolve gerando de novo.
- Teste completo depois de cada junção, não só antes.
- Só uma sessão mede desempenho ou filma por vez.
- Só abra agentes paralelos se a pessoa quiser: gasta mais.

## Git e segurança do trabalho

- Commit pequeno por fatia, quando a pessoa autorizar. Cópia de pasta não substitui commit, e commit local não substitui envio ao remoto.
- Modelos e áudio de origem precisam de lugar versionado ou com backup (Git LFS ou armazenamento externo). Perder a origem obriga a pagar de novo.
- `.gitignore` da engine desde o primeiro dia. Nada de chave, token ou save pessoal.
- Script não pode apontar para pasta temporária ou caminho pessoal.

## Custos de geração

1. Consulte o preço e estime: `peças × tentativas esperadas × preço`. Conte com perto de duas tentativas por peça até medir a sua taxa.
2. Peça um **teto** e avise em metade dele.
3. Piloto, medida da taxa de recusa, lote.
4. Registre cada geração. Use chave de idempotência se o serviço oferecer, e não repita chamada incerta: consulte a tarefa antes.
5. Derive variantes por script em vez de gerar.

## Continuar outro dia

Termine a sessão com: onde parou, o que falta, comando para rodar, o que não foi verificado e o próximo passo.
