# Roblox

Adaptação do método com base na documentação. As políticas mudam: confira em create.roblox.com/docs.

## Projeto em texto

**Rojo** sincroniza arquivos com o Studio e permite Git e editor externo. É de terceiros, não da Roblox. Fixe versões (Rokit) para todos usarem a mesma. Tipos com `--!strict`; Selene e StyLua para revisar e formatar.

```
src/server/   -> ServerScriptService      regras e dados
src/client/   -> StarterPlayerScripts     entrada, câmera, interface
src/shared/   -> ReplicatedStorage        tabelas e funções puras
```

O que está em `ReplicatedStorage` ou no cliente pode ser lido por qualquer jogador.

## Testes

- Funções puras em `shared` testam rápido.
- A API Open Cloud **Luau Execution** roda script sem janela dentro de um place publicado, útil em integração contínua. Cria-se a tarefa e consulta-se até terminar. Mudanças no place não são salvas sozinhas, **mas DataStore é real**: use um place de teste.
- Studio simula vários jogadores e atraso de rede.
- A chave de API fica em variável de ambiente, com o menor escopo possível.

## Regras de segurança

- O cliente mente. Em todo `RemoteEvent`, o servidor confere tipo, distância, posse, recarga e frequência.
- Preço, recompensa e dano só no servidor.
- `ProcessReceipt` precisa ser idempotente: a mesma compra pode chegar mais de uma vez.
- DataStore com `UpdateAsync`, `pcall`, nova tentativa e trava de sessão, para não duplicar item na troca de servidor.

## Arte e animação

- Malhas por FBX ou GLB, com os limites de triângulos e textura atuais da plataforma.
- R15 é o esqueleto padrão. Animação própria precisa ser enviada pela conta ou grupo dono da experiência, senão não toca.
- Conteúdo enviado passa por moderação.
- `StreamingEnabled` em mapa grande: o cliente não tem tudo carregado, então espere pelos objetos.

## Desempenho

Boa parte do público usa celular simples: teste nele. MicroProfiler e Developer Console (F9). Reduza peças soltas, scripts por objeto e transparência; ancore o que não se move.

## Design

A sessão começa em segundos, com amigos entrando e saindo. Ação antes de texto, objetivo visível e motivo para voltar. O público inclui crianças: sem pressão enganosa de compra, chat só pelos recursos oficiais com filtro, e itens aleatórios pagos seguem regra própria da plataforma.
