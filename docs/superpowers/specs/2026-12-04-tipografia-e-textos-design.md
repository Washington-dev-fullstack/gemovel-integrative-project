# Tipografia e textos: Newsreader nos títulos e revisão do microtexto

- **Data:** 4 dez 2026
- **Situação:** proposta; espera o sim da dupla, porque muda o `DESIGN.md` (v0.4 para v0.5).
- **Pedido:** Washington, em 4 dez 2026: trocar a fonte dos títulos, que tem partes finas e dificulta a leitura no celular, e deixar os textos à altura do sistema, da proposta e da interface.

## 1. Por que

A Bodoni Moda, a fonte dos títulos e do nome "Gemóvel", é uma didone: traços grossos ao lado de filetes muito finos. O `DESIGN.md` ainda fixa o tamanho óptico dela no corte de cartaz: 96 nos títulos de 42px e no nome, 72 nos de 28 e 32px. Esse corte foi desenhado para letras enormes. De 28 a 64px, no celular, os filetes ficam com menos de um pixel e as letras se partem (o "Boa tarde, Cida." do app da equipe). O tamanho óptico existe justamente para engrossar os filetes nos tamanhos menores ([Google Fonts](https://fonts.google.com/knowledge/glossary/optical_size_axis)); fixá-lo em 96 faz o contrário. O app da equipe ainda usa a Bodoni em 18px no topo, contra a regra do próprio `DESIGN.md` (só a partir de 28px).

Os textos já seguem a seção 11 do `DESIGN.md` (Voz e tom), mas alguns confundem: o filtro que diz "Estado: 3", a porcentagem sem nome nos cartões de imóvel, "Atrasada" duas vezes no mesmo cartão, rótulos de 11px em caixa alta no celular e erros que não dizem o que fazer.

## 2. Metas, não metas e o que seria fracasso

**Metas**
- Títulos e o nome legíveis de 18 a 96px, num celular simples e no computador, sem perder a voz elegante da marca.
- Textos claros e consistentes no admin, no app da equipe e na tela Entrar.
- `DESIGN.md`, tokens, demonstração (`site/`) e README contando a mesma história.

**Não metas**
- Mudar a Geist (texto e números) ou a Geist Mono do admin.
- Redesenhar telas, cores, espaçamentos ou fluxos.
- Reescrever as 135 mensagens da API: mudam só as que não dizem o que fazer.

**Seria fracasso, mesmo funcionando**
- O sistema ficar com cara de "mais um painel", sem a voz da marca.
- Um texto mudar no Flask e não na demonstração, ou o contrário.
- Um texto novo não caber onde o antigo cabia (botão, pílula, cabeçalho de tabela).

## 3. Restrições

- O `DESIGN.md` só muda com o sim da dupla.
- Fontes no próprio servidor, em `.woff2` com o subconjunto latino e licença SIL OFL (`DESIGN.md` §3).
- Cada mensagem da API mora em três lugares: o Python (`backend/gemovel`), o servidor da demonstração (`frontend/estaticos/js/demo/servidor.js`) e os testes que conferem a frase (`backend/testes` e `frontend/testes`).
- A pasta `site/` é gerada (`ferramentas/gerar_site.py`). Se o banco não foi recarregado no mesmo dia, a mudança do `dados.json` é desfeita (CLAUDE.md).
- Nada abaixo de 11px. Nada de travessão (—) nos textos da interface.

## 4. Abordagens

| | Fonte dos títulos | A favor | Contra |
|---|---|---|---|
| **A (escolhida)** | Newsreader | serifada feita para tela, com tamanho óptico de 6 a 72: engrossa sozinha nos tamanhos pequenos; mantém a voz elegante; a [biblioteca de fontes da taste-skill](https://github.com/Leonxlnx/taste-skill) a indica para hospedagem | um arquivo de cerca de 60 KB; continua serifada num app, e a taste-skill prefere sem serifa em software |
| B | Geist em tudo | a mais legível; nenhum arquivo novo | o sistema perde a voz da marca e fica igual a muitos painéis |
| C | Bricolage Grotesque | sem serifa com personalidade | nos tamanhos pequenos parece a Geist, e título e texto se confundem |

Washington escolheu a **A** em 4 dez 2026, depois de ver as três renderizadas no computador e no celular, ao lado da Bodoni.

## 5. Tipografia

### 5.1 Família e arquivo

- `--font-display: Newsreader, "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;`
- Um arquivo só, para o admin e o app da equipe: `frontend/estaticos/fontes/newsreader-latin-opsz-500-normal.woff2`, baixado do Google Fonts (Newsreader, tamanho óptico de 6 a 72, peso 500 fixo, subconjunto latino, cerca de 60 KB). O `@font-face` vai em `fontes.css` e `fontes-equipe.css`, com `font-weight: 500` e `font-display: swap`.
- Saem os três arquivos da Bodoni (`bodoni-moda-latin-500-normal`, `-opsz-normal` e `-opsz-italic`) e a classe `.enfase` (itálico), que nenhuma tela usa.

### 5.2 Tamanho óptico

`font-optical-sizing: auto` nos títulos: o navegador escolhe o corte pelo tamanho em px (um título de 28px usa o corte 28, mais firme; o nome em 96px usa o de 72). Saem os tokens `--opsz-display` e `--opsz-display-lg` e todo `font-variation-settings: "opsz"` (`base.css`, `cabecalho.css`, `celular.css`, `erro.css`).

### 5.3 Escala

Os tamanhos ficam. Mudam o espaçamento entre letras e a altura de linha: a Newsreader tem menos contraste e não pede o aperto da Bodoni, que encostaria as letras.

| Token | Tamanho | Altura de linha | Espaçamento |
|---|---|---|---|
| `display-sm` | 28px | 1.05 → 1.1 | −0.02em → −0.01em |
| `display-md` | 32px | 1.05 → 1.1 | −0.025em → −0.015em |
| `display-lg` | 42px | 1 → 1.05 | −0.035em → −0.02em |
| `display-xl` | 96px (64px no celular) | 0.95 | −0.035em → −0.025em |

Valores de partida, conferidos na tela: nenhuma letra encosta na outra e o acento do "ó" não é cortado.

### 5.4 Regras (`DESIGN.md` §1, §3, §7 e §9)

- Newsreader em títulos de 28px ou mais e no nome "Gemóvel" a partir de 18px. Nunca em números, tabelas, rótulos ou botões.
- No app da equipe, os títulos de grupo ("Atrasadas", "Em andamento", "Pendentes", "Concluídas") deixam a Geist Mono de 11px em caixa alta e passam à Geist 600, 13px, sem caixa alta, em `color-text-muted`. No celular, caixa alta pequena é o que mais custa a ler. O admin mantém as sobrelinhas em mono.
- §1 (tema visual): "Tipografia didone editorial" passa a "serifada de leitura (Newsreader) nos títulos: a voz da marca, firme em qualquer tela".
- Um Apêndice C registra o que a v0.5 mudou, como os apêndices A e B.

### 5.5 Fora do sistema

- README: `docs/readme/banner.svg` e `identidade.svg` refeitos com a Newsreader embutida; o selo do banner passa a "ALUGUEL POR TEMPORADA" (item 1 da lista em 6.2), e o parágrafo "Identidade visual" troca a Bodoni pela Newsreader. O gerador das imagens vai para `ferramentas/gerar_imagens_readme.py`, para a próxima troca não depender de um arquivo solto.
- `site/`: gerado de novo, com a fonte e os textos novos.

## 6. Textos

### 6.1 Regras novas na seção 11 (Voz e tom)

- **Linguagem simples** ([ISO 24495-1](https://www.ba.gov.br/bahiadigital/sites/site-bahiadigital/files/2025-11/Linguagem%20Simples%20-%20Cartilha%20Pr%C3%A1tica%20de%20Aplica%C3%A7%C3%A3o%20para%20o%20ba.gov_.br_.pdf)): frase curta, palavra comum, voz ativa.
- **Erro:** o que aconteceu e o que fazer, na voz do sistema: "Não conseguimos carregar a agenda." em vez de "Não deu para carregar a agenda." O "nós" já aparece em "Algo deu errado do nosso lado".
- **Número com nome visível:** "23% de ocupação", não "23%" sozinho. A dica de passar o mouse não existe no toque.
- **Filtro com vários valores** diz quais são ou que são escolhas ("Em curso e Futura", "3 escolhidos"), nunca só "3".
- **Sem abreviação em cabeçalho** quando couber ("Próxima entrada").
- **Sem travessão (—):** vírgula, dois-pontos ou ponto.

### 6.2 O que muda

| # | Onde | Antes | Depois |
|---|---|---|---|
| 1 | Entrar, selo acima do nome | Gestão de temporada | Aluguel por temporada |
| 2 | Entrar, abaixo do nome (linha nova) | (nada) | Reservas, limpeza e equipe no mesmo lugar. |
| 3 | Entrar, ajuda | Esqueceu a senha? Peça para quem administra redefinir. | Esqueceu a senha? Peça uma nova a quem administra o Gemóvel. |
| 4 | Entrar, erro (API) | E-mail ou senha não conferem. | E-mail ou senha incorretos. Confira e tente de novo. |
| 5 | Reservas, filtro Estado | "Estado: 3" (o padrão) | padrão: "Estado: Sem canceladas"; todos: "Estado: Todos"; dois: "Estado: Em curso e Futura"; três fora do padrão: "Estado: 3 escolhidos" |
| 6 | Reservas, filtro Imóvel com vários | "Imóvel: 3" | "Imóvel: 3 escolhidos" |
| 7 | Imóveis, cartão (na tabela, o cabeçalho já dá o nome) | 23% | 23% de ocupação |
| 8 | Imóveis, pílula | Hóspedes até sex, 20 nov | Com hóspedes até sex, 20 nov |
| 9 | Imóveis, filtro e coluna (e a observação do glossário na seção 11) | Prontidão | Situação |
| 10 | Imóveis, coluna da tabela | Próx. entrada | Próxima entrada |
| 11 | App da equipe, cartão atrasado | Atrasada · o prazo era 12:00 | O prazo era 12:00 (a pílula já diz Atrasada) |
| 12 | App da equipe, cartão atrasado sem prazo | Atrasada · era para 09:00 | Marcada para 09:00 |
| 13 | Erros de carregar, salvar, excluir e afins (cerca de 30, no JavaScript) | Não deu para carregar a agenda. | Não conseguimos carregar a agenda. |
| 14 | Desfazer depois do prazo (API) | Não dá mais para desfazer. | O tempo para desfazer acabou. |
| 15 | Campo de e-mail (API) | E-mail inválido. | Use um e-mail completo, como nome@exemplo.com. |
| 16 | Campo de horário (API) | Horário inválido. | Use um horário como 15:00. |
| 17 | Hóspedes da reserva (API) | Use pelo menos 1 hóspede. | A reserva precisa de pelo menos 1 hóspede. |
| 18 | Desativar imóvel com reservas (API) | Há 2 reservas futuras neste imóvel. | Há 2 reservas futuras neste imóvel. Cancele essas reservas antes de desativar. |

No item 13, quando o verbo é da pessoa e não do sistema, a frase descreve a situação: "Não deu para entrar agora. Confira a internet e tente de novo." passa a "Não conseguimos conectar. Confira a internet e tente de novo."

### 6.3 O que fica

O glossário, os botões ("Salvar reserva", "Começar limpeza"), os vazios, as datas e os números já seguem a seção 11. "Data inválida.", "Mês inválido.", "Número inválido." e "Valor inválido." ficam: os seletores da interface não deixam esses valores chegarem à API.

## 7. Como conferir

- Os testes do Python e do JavaScript passam, com as frases novas nos testes que conferem frases.
- Na tela: Entrar em 390px e em 1440px; o app da equipe em 390px, com tarefa atrasada (Rafael) e em andamento (Marcos); Visão geral; Reservas com o filtro de estado; Imóveis em cartões e em tabela; uma gaveta; a página 404.
- Uma busca por "Bodoni", "opsz" e "Não deu para" não acha nada fora do histórico do `DESIGN.md`.
- O `site/` e o banner do README mostram a fonte nova.

## 8. O que fica com quem constrói

- O valor final do espaçamento e da altura de linha (5.3), conferido na tela.
- O estilo da linha nova da tela Entrar (item 2): Geist 400, `text-lg`, `color-text-muted`, dentro dos tokens.
- Onde mora cada frase do item 13 (sai de uma busca).
- A ordem dos commits, um por parte: fonte, textos, README e `site/`.
