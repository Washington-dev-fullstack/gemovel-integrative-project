import {test} from "node:test";
import assert from "node:assert/strict";
import {medidorDeOcupacao} from "../estaticos/js/gavetas/imovel.js";

const imovel = {ativo: true, ocupacao_mes: {percentual: 23, noites: 7, noites_mes: 30}};
const visivel = (trecho) => String(trecho).match(/<span class="ocupacao__valor[^"]*"[^>]*>([^<]*)<\/span>/)?.[1];

test("ocupação no cartão: o número vem com o nome, porque a dica não existe no toque", () => {
  assert.equal(visivel(medidorDeOcupacao(imovel, {comNome: true})), "23% de ocupação");
});

test("ocupação na tabela: só o número, porque o cabeçalho já dá o nome", () => {
  assert.equal(visivel(medidorDeOcupacao(imovel)), "23%");
});
