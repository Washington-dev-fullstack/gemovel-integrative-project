import {test} from "node:test";
import assert from "node:assert/strict";
import {existsSync, readFileSync, readdirSync} from "node:fs";

const ESTATICOS = new URL("../estaticos/", import.meta.url);
const PAGINAS = new URL("../paginas/", import.meta.url);
const FOLHAS_DE_FONTES = ["css/fontes.css", "css/fontes-equipe.css"];

const ler = (url) => readFileSync(url, "utf8");
const arquivos = (pasta, extensao) => readdirSync(pasta, {recursive: true})
  .map((nome) => nome.replaceAll("\\", "/")).filter((nome) => nome.endsWith(extensao));

test("os títulos usam a Newsreader, com reserva serifada, no admin e no app da equipe", () => {
  const pilha = ler(new URL("css/tokens.css", ESTATICOS)).match(/--font-display:\s*([^;]+);/)?.[1];
  assert.match(pilha, /^Newsreader,.*,\s*serif$/);
  for (const folha of FOLHAS_DE_FONTES) assert.match(ler(new URL(folha, ESTATICOS)), /font-family:\s*"Newsreader"/, folha);
});

test("nenhuma folha de estilo fixa o eixo opsz nem cita a Bodoni", () => {
  for (const folha of arquivos(new URL("css/", ESTATICOS), ".css")) {
    const css = ler(new URL(`css/${folha}`, ESTATICOS));
    for (const proibido of [/[^\n]*(["']opsz["']|--opsz-)[^\n]*/, /[^\n]*bodoni[^\n]*/i]) {
      const linha = css.match(proibido)?.[0];
      assert.equal(linha, undefined, `${folha}: ${linha?.trim()}`);
    }
  }
});

test("todo @font-face aponta para um arquivo que existe e usa font-display: swap", () => {
  for (const folha of FOLHAS_DE_FONTES) {
    const url = new URL(folha, ESTATICOS);
    const blocos = ler(url).match(/@font-face\s*\{[^}]*\}/g) ?? [];
    assert.ok(blocos.length > 0, `${folha} sem @font-face`);
    for (const bloco of blocos) {
      assert.match(bloco, /font-display:\s*swap/, `${folha}: ${bloco}`);
      for (const [, caminho] of bloco.matchAll(/url\("([^"]+)"\)/g))
        assert.ok(existsSync(new URL(caminho, url)), `${folha} aponta para ${caminho}, que não existe`);
    }
  }
});

test("todo preload de fonte das páginas aponta para um arquivo que existe", () => {
  let vistos = 0;
  for (const pagina of arquivos(PAGINAS, ".html")) {
    for (const [, caminho] of ler(new URL(pagina, PAGINAS)).matchAll(/<link rel="preload" href="\/estaticos\/([^"]+)" as="font"/g)) {
      vistos++;
      assert.ok(existsSync(new URL(caminho, ESTATICOS)), `${pagina} pré-carrega ${caminho}, que não existe`);
    }
  }
  assert.ok(vistos > 0, "nenhum preload de fonte encontrado");
});

test("a pasta de fontes não guarda mais a Bodoni", () => {
  assert.deepEqual(readdirSync(new URL("fontes/", ESTATICOS)).filter((nome) => nome.startsWith("bodoni")), []);
});
