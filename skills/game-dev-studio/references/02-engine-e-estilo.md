# Engine e estilo

## Escolher a engine

Decida pela plataforma, depois pela equipe, depois pelo estilo.

| Situação | Primeira opção | Motivo | Cuidado |
|---|---|---|---|
| Solo ou dupla, 2D ou 3D estilizado, PC | **Godot** | Leve, código aberto, automação por linha de comando | Consoles pedem parceiro ou ferramenta de terceiros |
| Celular, muitos plugins, equipe que sabe C# | **Unity** | Ecossistema grande e exportação ampla | Conferir plano e licença atuais |
| 3D realista, terceira pessoa, máquina forte | **Unreal** | Luz, materiais e ferramentas de personagem prontos | Projeto pesado; Blueprint é difícil de revisar em texto |
| Abrir por link, sessão curta, protótipo | **Navegador** (Phaser 2D, three.js 3D) | Sem instalação | Memória, carregamento, áudio só após clique |
| Público jovem e social | **Roblox** | Público, servidores e pagamentos embutidos | Regras, estilo e receita da plataforma |

A engine que a pessoa já domina ganha do ideal teórico, salvo se a plataforma impedir. Trabalho com IA rende mais quando cenas, dados e testes são texto e rodam sem abrir o editor: verifique isso.

Dúvida entre duas? Meio dia em cada, com a mesma cena: um personagem andando, uma interação e o jogo exportado.

## 2D, pixel art ou 3D

| Critério | Pixel art | 2D desenhado | 3D estilizado |
|---|---|---|---|
| Custo do primeiro personagem | Baixo | Médio | Alto |
| Custo de nova arma ou roupa | Alto: refaz por direção e ação | Alto, menor com rig 2D | Baixo: encaixa em todas |
| Câmera livre | Não | Não | Sim |
| Luz e clima | Trabalho extra | Trabalho extra | Quase de graça |
| Consistência com IA | Difícil em muitas direções | Difícil | Melhor: o modelo é um só |

Conta que decide: `personagens × equipamentos visíveis × ações × direções`. Passou de algumas centenas de folhas, considere 3D, ou 3D renderizado em sprites.

## Fechar o estilo

1. Junte de 5 a 10 referências e transforme em **regras escritas**: câmera, contorno, paleta, luz, proporção, nível de detalhe, o que é proibido.
2. Monte um **alvo dentro do jogo**: um personagem, uma construção, uma planta, chão e um elemento de interface, na câmera real.
3. Mostre duas ou três direções diferentes de verdade, na mesma cena.
4. Aprovado, o alvo vira imagem de referência dos próximos lotes e cena de comparação permanente.

Descreva o estilo com atributos (materiais, forma, luz, pincel) em vez de "igual ao jogo X" ou ao nome de um artista vivo. Dá mais controle e evita copiar obra alheia.

## Trocar de estilo ou de dimensão no meio

Dá certo quando a simulação não depende do desenho. Faça numa cópia, com uma cena completa (dia, noite, clima, multidão), mantenha a versão antiga atrás de uma opção e compare lado a lado. Meça o custo por quadro antes de decidir. Troque a interface junto: pixel sobre mundo pintado parece erro.
