const state = {
  catalog: null,
  items: [],
  selected: null,
  category: null,
  query: "",
};

const elements = {
  identity: document.querySelector("#identity-name"),
  stats: document.querySelector("#stats"),
  search: document.querySelector("#search"),
  categories: document.querySelector("#categories"),
  resultCount: document.querySelector("#result-count"),
  documents: document.querySelector("#documents"),
  clearFilter: document.querySelector("#clear-filter"),
  loading: document.querySelector("#reader-loading"),
  article: document.querySelector("#article"),
  articleChips: document.querySelector("#article-chips"),
  articleTitle: document.querySelector("#article-title"),
  articleSummary: document.querySelector("#article-summary"),
  articlePath: document.querySelector("#article-path"),
  articleCards: document.querySelector("#article-cards"),
  articleBody: document.querySelector("#article-body"),
  relations: document.querySelector("#relations"),
  template: document.querySelector("#document-template"),
};

const { escapeHtml } = GrimorioMarkdown;

function visibleItems() {
  const query = state.query.trim().toLocaleLowerCase("es");
  return state.items.filter((item) => {
    if (state.category && item.category !== state.category) return false;
    if (!query) return true;
    return [item.title, item.path, item.summary, item.category, item.nodeId]
      .filter(Boolean)
      .some((value) => value.toLocaleLowerCase("es").includes(query));
  });
}

function renderCategories() {
  elements.categories.replaceChildren();
  for (const [category, count] of Object.entries(state.catalog.stats.categories)) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "category" + (state.category === category ? " active" : "");
    button.innerHTML = `${escapeHtml(category)} <span>${count}</span>`;
    button.addEventListener("click", () => {
      state.category = state.category === category ? null : category;
      renderCategories();
      renderDocuments();
    });
    elements.categories.append(button);
  }
}

function renderDocuments() {
  const items = visibleItems();
  elements.documents.replaceChildren();
  elements.resultCount.textContent = `${items.length} ${items.length === 1 ? "página" : "páginas"}`;
  for (const item of items) {
    const fragment = elements.template.content.cloneNode(true);
    const button = fragment.querySelector("button");
    button.dataset.path = item.path;
    button.classList.toggle("active", state.selected?.path === item.path);
    button.querySelector(".document-kind").textContent = item.category;
    button.querySelector("strong").textContent = item.title;
    button.querySelector("small").textContent = item.path;
    button.addEventListener("click", () => openDocument(item));
    elements.documents.append(fragment);
  }
  if (!items.length) {
    const message = document.createElement("p");
    message.className = "constellation-help";
    message.textContent = "No encontré una página con esas señales.";
    elements.documents.append(message);
  }
}

function renderRelations(item) {
  elements.relations.replaceChildren();
  const relations = item.nodeId ? state.catalog.relations[item.nodeId] || [] : [];
  if (!relations.length) {
    elements.relations.innerHTML = '<p class="constellation-help">Esta página todavía no tiene relaciones declaradas en el registro.</p>';
    return;
  }
  const byNode = new Map(state.items.filter((entry) => entry.nodeId).map((entry) => [entry.nodeId, entry]));
  for (const relation of relations) {
    const target = byNode.get(relation.other);
    const button = document.createElement("button");
    button.type = "button";
    button.className = "relation";
    button.disabled = !target;
    button.innerHTML = `<i class="${relation.direction}"></i><b>${escapeHtml(relation.direction === "out" ? relation.relation : `${relation.relation} · llega`)}</b><strong>${escapeHtml(target?.title || relation.other)}</strong><small>${escapeHtml(relation.reason)}</small>`;
    if (target) button.addEventListener("click", () => openDocument(target));
    elements.relations.append(button);
  }
}

async function openDocument(item, pushHistory = true, section = "") {
  state.selected = item;
  renderDocuments();
  renderRelations(item);
  elements.loading.hidden = true;
  elements.article.hidden = false;
  elements.articleTitle.textContent = item.title;
  elements.articleSummary.textContent = item.summary;
  elements.articlePath.textContent = item.path;
  elements.articleCards.replaceChildren();
  elements.articleCards.hidden = true;
  elements.articleChips.innerHTML = [item.category, item.status, item.maturity]
    .filter(Boolean)
    .map((value) => `<span class="chip">${escapeHtml(value)}</span>`)
    .join("");
  elements.articleBody.innerHTML = '<div class="empty-state"><span class="orb"></span><p>Leyendo la página…</p></div>';
  try {
    const response = await fetch(`/api/document?path=${encodeURIComponent(item.path)}`);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const documentPayload = await response.json();
    if (state.selected !== item) return;
    for (const card of documentPayload.cards) {
      const link = document.createElement("a");
      link.href = `/cartas#${encodeURIComponent(card.id)}`;
      link.textContent = `Ver carta · ${card.nombre}`;
      elements.articleCards.append(link);
    }
    elements.articleCards.hidden = !documentPayload.cards.length;
    const format = item.path.split(".").pop();
    const content = ["json", "toml"].includes(format)
      ? ["```" + format, documentPayload.content, "```"].join("\n")
      : documentPayload.content;
    elements.articleBody.innerHTML = GrimorioMarkdown.render(content, (target) => {
      const source = GrimorioMarkdown.resolveSource(item.path, target);
      if (!source || !state.items.some((entry) => entry.path === source.path)) return null;
      return "#" + encodeURIComponent(source.path + (source.fragment ? "#" + source.fragment : ""));
    });
    elements.articleBody.querySelectorAll('a[href^="#"]').forEach((link) => {
      link.addEventListener("click", (event) => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        const [path, fragment] = decodeURIComponent(link.hash.slice(1)).split("#");
        const linked = state.items.find((entry) => entry.path === path);
        if (linked) {
          event.preventDefault();
          openDocument(linked, true, fragment);
        }
      });
    });
  } catch (error) {
    if (state.selected !== item) return;
    elements.articleBody.innerHTML = `<p>No pude leer esta página: <code>${escapeHtml(error.message)}</code></p>`;
  }
  if (pushHistory) history.replaceState(null, "", "#" + encodeURIComponent(item.path + (section ? "#" + section : "")));
  const heading = section && Array.from(elements.articleBody.querySelectorAll("[data-section]"))
    .find((element) => element.dataset.section === section);
  const reader = document.querySelector("#document");
  (heading || reader).focus({ preventScroll: true });
  if (heading || pushHistory || location.hash) (heading || reader).scrollIntoView({ block: "start" });
}

async function start() {
  try {
    const response = await fetch("/api/catalog");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    state.catalog = await response.json();
    state.items = state.catalog.items;
    elements.identity.textContent = state.catalog.identity;
    elements.stats.textContent = `${state.catalog.stats.documents} páginas · ${state.catalog.stats.relations} relaciones`;
    renderCategories();
    renderDocuments();
    const [requestedPath, section] = decodeURIComponent(location.hash.slice(1)).split("#");
    const initial = state.items.find((item) => item.path === requestedPath)
      || state.items.find((item) => item.path.endsWith("memory/IDENTITY.md"))
      || state.items[0];
    if (initial) await openDocument(initial, false, section);
  } catch (error) {
    elements.loading.innerHTML = `<h2>No pude abrir el catálogo</h2><p><code>${escapeHtml(error.message)}</code></p>`;
  }
}

elements.search.addEventListener("input", (event) => {
  state.query = event.target.value;
  renderDocuments();
});
elements.clearFilter.addEventListener("click", () => {
  state.category = null;
  state.query = "";
  elements.search.value = "";
  renderCategories();
  renderDocuments();
});
document.addEventListener("keydown", (event) => {
  if (event.key === "/" && document.activeElement !== elements.search) {
    event.preventDefault();
    elements.search.focus();
  }
  if (event.key === "Escape" && document.activeElement === elements.search) {
    elements.search.value = "";
    state.query = "";
    elements.search.blur();
    renderDocuments();
  }
});

start();
