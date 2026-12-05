import {test} from "node:test";
import assert from "node:assert/strict";
import {rotuloDoFiltro} from "../estaticos/js/nucleo/filtros.js";

const SITUACOES = {futura: "Futura", em_curso: "Em curso", concluida: "Concluída", cancelada: "Cancelada"};
const ESTADOS_PADRAO = ["futura", "em_curso", "concluida"];
const estado = (escolhidos) => rotuloDoFiltro(escolhidos, {nomes: (e) => SITUACOES[e], total: 4, vazio: "Nenhum",
  padrao: ESTADOS_PADRAO, rotuloPadrao: "Sem canceladas", nomesAte: 2});

test("filtro de estado: o padrão diz o que é, em qualquer ordem", () => {
  assert.equal(estado(["futura", "em_curso", "concluida"]), "Sem canceladas");
  assert.equal(estado(["concluida", "futura", "em_curso"]), "Sem canceladas");
});

test("filtro de estado: todos, um, dois e nenhum", () => {
  assert.equal(estado(["futura", "em_curso", "concluida", "cancelada"]), "Todos");
  assert.equal(estado(["futura"]), "Futura");
  assert.equal(estado(["em_curso", "futura"]), "Em curso e Futura");
  assert.equal(estado([]), "Nenhum");
});

test("filtro de estado: três fora do padrão são escolhas, não só o número", () => {
  assert.equal(estado(["futura", "em_curso", "cancelada"]), "3 escolhidos");
});

const IMOVEIS = {3: "Apto Jardins", 5: "Casa da Praia"};
const imovel = (escolhidos, total = 9) => rotuloDoFiltro(escolhidos, {nomes: (id) => IMOVEIS[id], total, vazio: "Todos"});

test("filtro de imóvel: todos sem escolha, o nome de um, a contagem de vários", () => {
  assert.equal(imovel([]), "Todos");
  assert.equal(imovel([3]), "Apto Jardins");
  assert.equal(imovel([3, 5]), "2 escolhidos");
});

test("filtro de imóvel: sem o nome do escolhido (URL antiga), conta no singular", () => {
  assert.equal(imovel([99]), "1 escolhido");
});

test("filtro de imóvel: antes de a lista chegar (total 0), não diz Todos", () => {
  assert.equal(imovel([3, 5], 0), "2 escolhidos");
});

test("filtro de situação: as palavras no feminino", () => {
  const PRONTIDAO = {hospedes: "Hóspedes", limpeza_pendente: "Limpeza pendente", limpando: "Limpando", pronto: "Pronto",
    limpeza_atrasada: "Limpeza atrasada"};
  const situacao = (escolhidos) => rotuloDoFiltro(escolhidos, {nomes: (p) => PRONTIDAO[p], total: 5, vazio: "Todas",
    todos: "Todas", varios: "escolhidas", nomesAte: 2});
  assert.equal(situacao(["limpando", "pronto"]), "Limpando e Pronto");
  assert.equal(situacao(["hospedes", "limpando", "pronto"]), "3 escolhidas");
  assert.equal(situacao(Object.keys(PRONTIDAO)), "Todas");
});

test("filtro de imóvel: com um escolhido sem nome, nunca diz Todos, mesmo alcançando o total", () => {
  assert.equal(imovel([99], 1), "1 escolhido");
  assert.equal(imovel([3, 99], 2), "2 escolhidos");
});
