# Tipografia e textos: plano de implementação

> **Para agentes:** SUB-SKILL OBRIGATÓRIA: use superpowers:subagent-driven-development (recomendado) ou superpowers:executing-plans para implementar este plano tarefa por tarefa. Os passos usam caixas (`- [ ]`) para acompanhar.

**Objetivo:** trocar a Bodoni pela Newsreader nos títulos e aplicar as 18 mudanças de texto da proposta, com o `DESIGN.md`, a demonstração e o README acompanhando.

**Arquitetura:** a fonte muda pelos tokens (`--font-display`, espaçamentos) e pelas classes `display-*`; os textos mudam onde moram (páginas Jinja, módulos JS, Python da API e o servidor da demonstração). As duas regras novas com lógica (rótulo de filtro com vários valores e a linha de estado do cartão da equipe) ficam em funções puras de `nucleo/`, testadas com `node --test`.

**Tecnologias:** CSS em camadas, módulos ES sem build, Flask, `unittest`, `node --test`, Chrome headless para as capturas.

**Proposta:** `docs/superpowers/specs/2026-12-04-tipografia-e-textos-design.md` (este plano argumenta a partir dela; leia as duas).

## Restrições gerais

- `--font-display: Newsreader, "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;`
- Arquivo único: `frontend/estaticos/fontes/newsreader-latin-opsz-500-normal.woff2` (Google Fonts, `Newsreader:opsz,wght@6..72,500`, subconjunto latino, ~60 KB), com `font-weight: 500` e `font-display: swap`.
- Títulos com `font-optical-sizing: auto`; nenhum `font-variation-settings: "opsz"` e nenhum token `--opsz-*`.
- Espaçamento: `display-sm` −0.01em, `display-md` −0.015em, `display-lg` −0.02em, `display-xl` −0.025em. Altura de linha: sm e md 1.1, lg 1.05, xl 0.95.
- Newsreader só em títulos de 28px ou mais e no nome "Gemóvel" a partir de 18px.
- Textos: frases da tabela 6.2 da proposta, exatamente como estão. Sem travessão (—) na interface.
- Cada frase da API muda em três lugares: Python, `frontend/estaticos/js/demo/servidor.js` e os testes que a conferem.
- Testes do Python precisam do MySQL do XAMPP ligado e dos dados de exemplo intactos. Se as contagens falharem porque os dados mudaram, pergunte ao Washington antes de recarregar o `01` e o `02` (recarregar apaga o que ele cadastrou).
- Um commit por tarefa, em português, com `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; push para `origin main` no fim.

## Foco da revisão

1. **"Gemóvel" de 64px num celular de 390px:** com altura de linha 0.95, o acento do "ó" não pode ser cortado nem o nome passar da largura. Conferido na captura da Tarefa 1.
2. **Filtro de estado sem nenhuma caixa marcada** (`estado=nenhum` na URL): o botão diz "Estado: Nenhum", não "Estado: 0". Teste na Tarefa 2.
3. **Dois imóveis escolhidos:** "Imóvel: 2 escolhidos", nunca os dois nomes, que estourariam o botão. Teste na Tarefa 2.
4. **Demonstração com a frase antiga** enquanto o Flask responde a nova: `demo.test.js` confere as frases novas de login e de desfazer. Teste na Tarefa 4.
5. **Fonte que não carrega** (rede lenta ou bloqueada): todo `@font-face` tem `font-display: swap` e a pilha de reserva segura o título. Teste na Tarefa 1.

---

### Tarefa 1: Newsreader nos títulos

**Arquivos:**
- Criar: `frontend/estaticos/fontes/newsreader-latin-opsz-500-normal.woff2`, `frontend/testes/fontes.test.js`
- Mudar: `frontend/estaticos/css/tokens.css` (linhas 45 e 69-74), `fontes.css`, `fontes-equipe.css`, `base.css` (79-84), `componentes/cabecalho.css` (26-38), `celular.css` (59), `telas/erro.css` (29-34), `telas/minhas-tarefas.css` (7, 15-23), `DESIGN.md` (§1, §3, §7, §9, histórico e Apêndice C)
- Apagar: os três `bodoni-moda-*.woff2`

- [ ] **Passo 1: escrever `fontes.test.js`**, que falha hoje:
  - `--font-display` em `tokens.css` começa com `Newsreader`;
  - nenhum `.css` de `frontend/estaticos/css` contém `Bodoni` ou `opsz`;
  - todo `url("../fontes/…")` de `fontes.css` e `fontes-equipe.css` existe no disco, e todo `@font-face` tem `font-display: swap`;
  - nenhum arquivo de `frontend/estaticos/fontes` começa com `bodoni`.
- [ ] **Passo 2:** `cd frontend && node --test testes/fontes.test.js`. Esperado: falha nas quatro asserções.
- [ ] **Passo 3: baixar a fonte** (o Washington aprovou em 4 dez 2026): pegar a URL `latin` do CSS de `https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500&display=swap` (com um User-Agent de navegador, para vir `woff2`) e salvar com o nome acima. Conferir o tamanho (~60 KB).
- [ ] **Passo 4: aplicar a fonte**: o `@font-face` novo nos dois arquivos de fontes (sai o da Bodoni, e o itálico); os tokens das restrições gerais; `font-optical-sizing: auto` e as alturas de linha nas classes `display-*`; sai `.enfase`; `cabecalho.css`, `celular.css` e `erro.css` sem `font-variation-settings`. Em `minhas-tarefas.css`, `.minhas-tarefas__titulo-grupo` passa a `font: 600 var(--text-sm)/1.4 var(--font-ui)` (13px), sem caixa alta e sem espaçamento de caixa alta, em `var(--color-text-muted)`.
- [ ] **Passo 5: apagar os três arquivos da Bodoni** e rodar `node --test testes/fontes.test.js`. Esperado: passa.
- [ ] **Passo 6: `DESIGN.md` v0.5** (seções da proposta 5.1 a 5.4): §1 com a nova linha da tipografia; §3 com a família, o arquivo, as regras e a tabela (Newsreader 500 nas quatro linhas `display-*`, com os valores novos); §7 e §9 com "Newsreader só a partir de 28px, e no nome a partir de 18px"; histórico com a v0.5; Apêndice C com o antes e depois.
- [ ] **Passo 7: conferir na tela**: gerar o `site/` sem banco (`ler_dados` trocado por uma função que devolve os `dados` do `dados.json` atual), servir com a configuração `gemovel-pages` do `.claude/launch.json` e capturar, em escala 1 e 2: Entrar em 390 e 1440px, Visão geral em 1440px, Minhas tarefas em 390px (contas `rafael@` e `marcos@`). Esperado: o "ó" inteiro, nenhuma letra encostada, título sem quebra estranha. Depois, `git restore site/` (o `site/` só entra na Tarefa 5).
- [ ] **Passo 8: rodar todos os testes do JS** (`node --test "testes/*.test.js"`) e fazer o commit: "Newsreader nos títulos no lugar da Bodoni".

### Tarefa 2: rótulos de filtro e linha de estado da equipe

**Arquivos:**
- Criar: `frontend/estaticos/js/nucleo/filtros.js`, `frontend/testes/filtros.test.js`
- Mudar: `frontend/estaticos/js/telas/reservas.js` (156-158), `frontend/estaticos/js/nucleo/tarefas.js` (`linhaDoEstado`, 127-138), `frontend/testes/tarefas.test.js` (128-132)

**Interfaces:**
- Produz: `rotuloDoFiltro(escolhidos: Array<string|number>, {nomes: (valor) => string, total: number, vazio: string, padrao?: Array, rotuloPadrao?: string, nomesAte?: number = 1}) -> string`

- [ ] **Passo 1: escrever `filtros.test.js`** com estes casos (nomes de estado de `SITUACOES`):
  - `rotuloDoFiltro(["futura", "em_curso", "concluida"], {…, padrao: ESTADOS_PADRAO, rotuloPadrao: "Sem canceladas"})` → `"Sem canceladas"` (em qualquer ordem);
  - os quatro estados (`total: 4`) → `"Todos"`;
  - `["futura"]` → `"Futura"`;
  - `["em_curso", "futura"]` com `nomesAte: 2` → `"Em curso e Futura"`;
  - três estados fora do padrão → `"3 escolhidos"`;
  - `[]` com `vazio: "Nenhum"` → `"Nenhum"`;
  - imóveis: `[]` com `vazio: "Todos"` → `"Todos"`; `[3]` → o nome do imóvel 3; `[3, 5]` com `nomesAte: 1` → `"2 escolhidos"`.
- [ ] **Passo 2: mudar as expectativas de `tarefas.test.js`**: `"O prazo era 12:00"`, `"O prazo era qui, 12 nov 12:00"`, `"Marcada para 09:00"` (o `tom` continua `"atrasada"`).
- [ ] **Passo 3:** `node --test testes/filtros.test.js testes/tarefas.test.js`. Esperado: falha (módulo ausente e textos antigos).
- [ ] **Passo 4: implementar** `rotuloDoFiltro` em `nucleo/filtros.js`; usar em `rotularFiltros` de `reservas.js` (estado: `vazio: "Nenhum"`, `padrao: ESTADOS_PADRAO`, `rotuloPadrao: "Sem canceladas"`, `nomesAte: 2`; imóvel: `vazio: "Todos"`); trocar os dois textos de `linhaDoEstado`.
- [ ] **Passo 5:** `node --test "testes/*.test.js"`. Esperado: passa.
- [ ] **Passo 6: commit** "Filtros dizem o que está escolhido; cartão atrasado sem repetir".

### Tarefa 3: textos das telas

**Arquivos:**
- Mudar: `frontend/paginas/entrar.html`, `frontend/estaticos/css/telas/entrar.css`, `frontend/paginas/admin/imoveis.html`, `frontend/estaticos/js/telas/imoveis.js`, `frontend/estaticos/js/gavetas/imovel.js` (28 e 42-45), os módulos com "Não deu para" (busca com `rg "Não deu para" frontend/estaticos/js`), `DESIGN.md` §11

- [ ] **Passo 1: Entrar** (itens 1 a 3): selo "Aluguel por temporada"; a linha nova "Reservas, limpeza e equipe no mesmo lugar." logo abaixo do nome, em Geist 400, `text-lg`, `color-text-muted`; a ajuda "Esqueceu a senha? Peça uma nova a quem administra o Gemóvel."
- [ ] **Passo 2: Imóveis** (itens 7 a 10): no cartão, `23% de ocupação` visível (só no cartão; a tabela fica com o número); a pílula "Com hóspedes até {data}"; "Prontidão" vira "Situação" no filtro e na coluna; "Próx. entrada" vira "Próxima entrada".
- [ ] **Passo 3: erros** (item 13): cada "Não deu para X" vira "Não conseguimos X"; o de `telas/entrar.js` vira "Não conseguimos conectar. Confira a internet e tente de novo."
- [ ] **Passo 4: `DESIGN.md` §11** com as regras de 6.1 da proposta e o glossário ("limpando · pronto": "situação do imóvel para a próxima entrada").
- [ ] **Passo 5: conferir**: `rg "Não deu para|Prontidão|Próx\. entrada" frontend` não acha nada; `node --test "testes/*.test.js"` passa; captura de Entrar (390 e 1440px) e de Imóveis em cartões, como no passo 7 da Tarefa 1.
- [ ] **Passo 6: commit** "Textos das telas mais claros (linguagem simples)".

### Tarefa 4: mensagens da API

**Arquivos:**
- Mudar: `backend/gemovel/rotas/sessao.py:16`, `backend/gemovel/dominio/tarefa.py:165`, `backend/gemovel/dominio/validacao.py:78`, `backend/gemovel/rotas/entrada.py:88`, `backend/gemovel/dominio/reserva.py:132`, `backend/gemovel/rotas/imoveis.py:135-136`, `frontend/estaticos/js/demo/servidor.js` (119, 431, 535, 562, 746)
- Testes: `backend/testes/test_api_sessao.py:38`, `test_api_tarefas.py:215`, `test_dominio_tarefa.py:95`, `test_api_hospedes.py:67`, `test_dominio_hospede.py:19`, `test_dominio_usuario.py:45`, `test_entrada.py:40`, `test_dominio_reserva.py:58`, `test_api_imoveis.py:105-108`, `frontend/testes/api.test.js:46`, `frontend/testes/demo.test.js:119`

- [ ] **Passo 1: mudar as expectativas dos testes** para as frases dos itens 4 e 14 a 18 (no imóvel, as duas: "Há 1 reserva futura neste imóvel. Cancele essa reserva antes de desativar." e "Há 2 reservas futuras neste imóvel. Cancele essas reservas antes de desativar."). Em `demo.test.js`, acrescentar a asserção da frase de login recusado.
- [ ] **Passo 2: rodar** os testes do Python e do JS. Esperado: falham só os que conferem essas frases.
- [ ] **Passo 3: trocar as frases** no Python e no `servidor.js`.
- [ ] **Passo 4: rodar todos os testes** (Python e JS). Esperado: passam.
- [ ] **Passo 5: commit** "Mensagens da API dizem como resolver".

### Tarefa 5: demonstração e README

**Arquivos:**
- Criar: `ferramentas/gerar_imagens_readme.py` (o gerador do banner, da faixa de identidade e do divisor, agora com a Newsreader embutida e o selo "ALUGUEL POR TEMPORADA")
- Mudar: `docs/readme/*.svg`, `docs/readme/*.webp`, `README.md` (parágrafo "Identidade visual"), `site/`

- [ ] **Passo 1: gerar o `site/`** com `backend/.venv/Scripts/python ferramentas/gerar_site.py` (MySQL ligado). Se o banco não foi recarregado hoje, `git restore site/estaticos/demo/dados.json`. Sem MySQL, o mesmo gerador com `ler_dados` trocado, como na Tarefa 1, e o mesmo `restore`.
- [ ] **Passo 2: refazer as imagens**: `backend/.venv/Scripts/python ferramentas/gerar_imagens_readme.py` e as seis capturas (mesmas telas e contas da versão atual) a partir do `site/` novo.
- [ ] **Passo 3: README**: "Os títulos usam a Bodoni Moda" passa a "Os títulos usam a Newsreader".
- [ ] **Passo 4: conferir**: abrir o banner e uma captura; `rg -i "bodoni" --glob "!DESIGN.md" --glob "!docs/superpowers/**"` não acha nada.
- [ ] **Passo 5: commit** "Demonstração e README com a Newsreader" e push para `origin main`; conferir o README no GitHub e a demonstração publicada.
