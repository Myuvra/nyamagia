"use strict";

(() => {
  const cartas = Array.from(document.querySelectorAll("article.carta[id]"));
  const sacar = document.getElementById("sacar");
  const imprimir = document.getElementById("imprimir");
  let disponibles = [];

  const fichas = Array.from(document.querySelectorAll(".glosa[data-source]"));
  const porFuente = new Map();
  for (const ficha of fichas) {
    if (!porFuente.has(ficha.dataset.source)) porFuente.set(ficha.dataset.source, ficha.id);
  }
  const biblioteca = new Set(JSON.parse(document.getElementById("mazo").dataset.libraryPaths || "[]"));
  function abrirFicha() {
    const ficha = document.getElementById(location.hash.slice(1));
    if (!ficha || !ficha.classList.contains("glosa")) return;
    const original = ficha.querySelector(".markdown-source");
    if (!original) return;
    const lectura = document.createElement("div");
    lectura.className = "markdown";
    const path = ficha.dataset.source.split("#")[0];
    lectura.innerHTML = GrimorioMarkdown.render(original.textContent, (target) => {
      const source = GrimorioMarkdown.resolveSource(path, target);
      if (!source) return null;
      const key = source.path + (source.fragment ? "#" + source.fragment : "");
      const incluida = porFuente.get(key);
      if (incluida) return "#" + incluida;
      return biblioteca.has(source.path) ? "/#" + encodeURIComponent(key) : null;
    });
    original.replaceWith(lectura);
  }
  window.addEventListener("hashchange", abrirFicha);
  abrirFicha();

  if (sacar && cartas.length) {
    sacar.hidden = false;
    sacar.addEventListener("click", () => {
      if (!disponibles.length) disponibles = cartas.slice();
      const posicion = Math.floor(Math.random() * disponibles.length);
      const [carta] = disponibles.splice(posicion, 1);
      window.location.hash = carta.id;
      carta.focus();
    });
  }

  if (imprimir) {
    imprimir.hidden = false;
    imprimir.addEventListener("click", () => window.print());
  }
})();
