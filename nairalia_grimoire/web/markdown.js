// Lector común de la Biblioteca y de las fichas, también en el HTML portátil.
const GrimorioMarkdown = (() => {
  const escapeHtml = (value) => String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");

  function resolveSource(currentPath, target) {
    if (!target || /^[a-z][a-z\d+.-]*:/i.test(target) || /^[\\/]/.test(target)) return null;
    const [relative, fragment = ""] = target.split("#");
    const parts = currentPath.split("/");
    if (relative) {
      parts.pop();
      for (const part of relative.replaceAll("\\", "/").split("/")) {
        if (!part || part === ".") continue;
        if (part !== "..") parts.push(part);
        else if (parts.length) parts.pop();
        else return null;
      }
    }
    return { path: parts.join("/"), fragment };
  }

  function inlineMarkdown(value, resolveLink) {
    const tokens = /(`+)(.+?)\1|\[([^\]]+)\]\(([^)\s]+)\)|\*\*(.+?)\*\*|__(.+?)__|\*([^*]+)\*|(?<![\p{L}\p{N}_])_([^_]+)_(?![\p{L}\p{N}_])/gu;
    let output = "";
    let end = 0;
    for (const match of value.matchAll(tokens)) {
      output += escapeHtml(value.slice(end, match.index));
      const [, ticks, code, label, target, bold, boldAlt, italic, italicAlt] = match;
      if (ticks) {
        output += "<code>" + escapeHtml(code) + "</code>";
      } else if (label !== undefined) {
        const href = /^(https?:\/\/|mailto:)/i.test(target) ? target : resolveLink(target);
        const caption = inlineMarkdown(label, resolveLink);
        output += href ? '<a href="' + escapeHtml(href) + '">' + caption + "</a>"
          : '<span title="' + escapeHtml(target) + '">' + caption + "</span>";
      } else if (bold || boldAlt) {
        output += "<strong>" + inlineMarkdown(bold || boldAlt, resolveLink) + "</strong>";
      } else {
        output += "<em>" + inlineMarkdown(italic || italicAlt, resolveLink) + "</em>";
      }
      end = match.index + match[0].length;
    }
    return output + escapeHtml(value.slice(end));
  }

  function render(markdown, resolveLink) {
    const normalized = markdown.replaceAll("\r\n", "\n").replaceAll("\r", "\n");
    const withoutFrontmatter = normalized.startsWith("---\n")
      ? normalized.replace(/^---\n[\s\S]*?\n---\n/, "")
      : normalized;
    const codeBlocks = [];
    const protectedText = withoutFrontmatter.replace(/```([^\n]*)\n([\s\S]*?)```/g, (_, language, code) => {
      const index = codeBlocks.push(`<pre><code data-language="${escapeHtml(language.trim())}">${escapeHtml(code.trimEnd())}</code></pre>`) - 1;
      return `\n@@CODEBLOCK_${index}@@\n`;
    });
    const lines = protectedText.split("\n");
    const output = [];
    let paragraph = [];
    let list = null;

    const flushParagraph = () => {
      if (paragraph.length) {
        output.push(`<p>${inlineMarkdown(paragraph.join(" "), resolveLink)}</p>`);
        paragraph = [];
      }
    };
    const flushList = () => {
      if (list) {
        output.push(`<${list.type}>${list.items.map((item) => `<li>${inlineMarkdown(item, resolveLink)}</li>`).join("")}</${list.type}>`);
        list = null;
      }
    };

    for (let index = 0; index < lines.length; index += 1) {
      const line = lines[index];
      const trimmed = line.trim();
      if (!trimmed) { flushParagraph(); flushList(); continue; }
      const code = trimmed.match(/^@@CODEBLOCK_(\d+)@@$/);
      if (code) { flushParagraph(); flushList(); output.push(codeBlocks[Number(code[1])]); continue; }
      if (/^\|.+\|$/.test(trimmed) && index + 1 < lines.length && /^\|?[\s:|-]+\|?$/.test(lines[index + 1].trim())) {
        flushParagraph(); flushList();
        const headers = trimmed.slice(1, -1).split("|").map((cell) => cell.trim());
        const rows = [];
        index += 2;
        while (index < lines.length && /^\|.+\|$/.test(lines[index].trim())) {
          rows.push(lines[index].trim().slice(1, -1).split("|").map((cell) => cell.trim()));
          index += 1;
        }
        index -= 1;
        output.push(`<table><thead><tr>${headers.map((cell) => `<th>${inlineMarkdown(cell, resolveLink)}</th>`).join("")}</tr></thead><tbody>${rows.map((row) => `<tr>${row.map((cell) => `<td>${inlineMarkdown(cell, resolveLink)}</td>`).join("")}</tr>`).join("")}</tbody></table>`);
        continue;
      }
      const heading = trimmed.match(/^(#{1,6})\s+(.+)$/);
      if (heading) {
        flushParagraph();
        flushList();
        const level = heading[1].length;
        const anchor = heading[2].toLowerCase().replace(/[^\p{L}\p{N}_\s-]/gu, "").replaceAll(" ", "-");
        output.push(`<h${level} data-section="${escapeHtml(anchor)}" tabindex="-1">${inlineMarkdown(heading[2], resolveLink)}</h${level}>`);
        continue;
      }
      const quote = trimmed.match(/^>\s?(.*)$/);
      if (quote) { flushParagraph(); flushList(); output.push(`<blockquote><p>${inlineMarkdown(quote[1], resolveLink)}</p></blockquote>`); continue; }
      const unordered = trimmed.match(/^[-*]\s+(.+)$/);
      const ordered = trimmed.match(/^\d+[.)]\s+(.+)$/);
      if (unordered || ordered) {
        flushParagraph();
        const type = ordered ? "ol" : "ul";
        if (list && list.type !== type) flushList();
        if (!list) list = { type, items: [] };
        list.items.push((ordered || unordered)[1]);
        continue;
      }
      if (/^---+$/.test(trimmed)) { flushParagraph(); flushList(); output.push("<hr>"); continue; }
      if (list && /^\s/.test(line)) {
        list.items[list.items.length - 1] += " " + trimmed;
        continue;
      }
      flushList();
      paragraph.push(trimmed);
    }
    flushParagraph(); flushList();
    return output.join("\n");
  }

  return { render, resolveSource, escapeHtml };
})();
