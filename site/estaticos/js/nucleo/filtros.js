// O valor que o botão de um filtro de várias escolhas mostra (DESIGN.md §11): diz quais são as
// escolhas, ou que são escolhas, e nunca só o número ("Estado: 3" não diz nada).

const LISTA = new Intl.ListFormat("pt-BR", {type: "conjunction"});

/**
 * Nada escolhido dá `vazio`; o conjunto `padrao`, em qualquer ordem, dá `rotuloPadrao`; até `nomesAte`
 * escolhas com nome, os nomes ("Em curso e Futura"); as `total` opções, `todos`; o resto, a contagem
 * ("3 escolhidos", "1 escolhido"). Com `total` 0 (a lista ainda não chegou), nunca diz `todos`.
 */
export function rotuloDoFiltro(escolhidos, {nomes, total, vazio, padrao, rotuloPadrao, nomesAte = 1, todos = "Todos",
  varios = "escolhidos"}) {
  const unicos = [...new Set(escolhidos)];
  if (!unicos.length) return vazio;
  if (rotuloPadrao && padrao?.length === unicos.length && padrao.every((valor) => unicos.includes(valor))) return rotuloPadrao;
  const rotulos = unicos.map(nomes);
  if (unicos.length <= nomesAte && rotulos.every(Boolean)) return LISTA.format(rotulos);
  if (total > 0 && unicos.length >= total && rotulos.every(Boolean)) return todos;
  return `${unicos.length} ${unicos.length === 1 ? varios.replace(/s$/, "") : varios}`;
}
