const byId = id => document.getElementById(id);
const theme = byId("theme");
function setTheme(dark) {
  document.documentElement.dataset.theme = dark ? "dark" : "light";
  theme.setAttribute("aria-pressed", String(dark));
}
let saved;
try { saved = localStorage.getItem("tori-docs-theme"); } catch {}
setTheme(saved ? saved === "dark" : matchMedia("(prefers-color-scheme: dark)").matches);
theme.onclick = () => {
  setTheme(document.documentElement.dataset.theme !== "dark");
  try { localStorage.setItem("tori-docs-theme", document.documentElement.dataset.theme); } catch {}
};

const menu = byId("menu");
const chapters = byId("chapters");
function showMenu(show) {
  menu.setAttribute("aria-expanded", String(show));
  chapters.classList.toggle("open", show);
  if (show) chapters.querySelector("[aria-current]").focus();
}
menu.onclick = () => showMenu(!chapters.classList.contains("open"));
document.addEventListener("click", event => {
  if (!menu.contains(event.target) && !chapters.contains(event.target)) showMenu(false);
});
document.addEventListener("focusin", event => {
  if (event.target !== menu && !chapters.contains(event.target)) showMenu(false);
});
const active = chapters.querySelector("[aria-current]");
if (active.offsetTop + active.offsetHeight > chapters.clientHeight) {
  chapters.scrollTop = active.offsetTop - chapters.clientHeight / 2;
}

const outline = [...document.querySelectorAll("aside nav a")];
function trackSection() {
  const atEnd = Math.ceil(scrollY + innerHeight) >= document.documentElement.scrollHeight;
  const current = atEnd ? outline.at(-1) :
    outline.findLast(a => byId(a.hash.slice(1)).getBoundingClientRect().top <= 110);
  for (const item of outline) {
    if (item === current) item.setAttribute("aria-current", "location");
    else item.removeAttribute("aria-current");
  }
}
window.addEventListener("scroll", trackSection, { passive: true });
trackSection();

for (const button of document.querySelectorAll(".requests button")) {
  button.onclick = () => {
    for (const row of button.parentNode.querySelectorAll("button")) {
      row.setAttribute("aria-pressed", String(row === button));
      byId(row.getAttribute("aria-controls")).hidden = row !== button;
    }
  };
}
for (const button of document.querySelectorAll(".copy")) {
  button.onclick = async () => {
    const code = button.closest(".snippet").querySelector("code");
    try {
      await navigator.clipboard.writeText(code.textContent);
      button.textContent = "Copied";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent = "Press Ctrl/⌘+C";
    }
    setTimeout(() => { button.textContent = "Copy"; }, 2200);
  };
}

const dialog = byId("finder");
const input = dialog.querySelector("input");
const results = byId("results");
const index = window.toriIndex.map(item => ({
  ...item, name: item.title.toLowerCase(), section: item.heading.toLowerCase(),
  body: item.text.replace(/\s+/g, " ").trim(),
}));
function search() {
  const query = input.value.trim().toLowerCase();
  const words = query.split(/\s+/);
  const hits = [];
  for (const item of index) {
    if (!query && item.heading) continue;
    const text = item.body.toLowerCase();
    let score = 0;
    for (const word of words) {
      const weight = item.section.includes(word) ? 6 : item.name.includes(word) ? (item.heading ? 3 : 7) :
        text.includes(word) ? 1 : 0;
      if (!weight) { score = 0; break; }
      score += weight;
    }
    if (score) hits.push({ item, score });
  }
  hits.sort((a, b) => b.score - a.score);
  dialog.querySelector("p").textContent = query ?
    (hits.length ? `${hits.length} matching section${hits.length === 1 ? "" : "s"}` : "No matches. Try a shorter phrase.") :
    "Browse the guide";
  results.replaceChildren();
  for (const { item } of hits) {
    const link = document.createElement("a");
    link.href = item.url;
    link.textContent = item.title + (item.heading ? " › " + item.heading : "");
    if (query) {
      const snippet = document.createElement("small");
      const start = Math.max(0, item.body.toLowerCase().indexOf(words.at(-1)) - 42);
      snippet.textContent = (start ? "…" : "") + item.body.slice(start, start + 130) + (item.body.length > start + 130 ? "…" : "");
      link.append(snippet);
    }
    link.onclick = () => dialog.close();
    results.append(link);
  }
  results.scrollTop = 0;
}
function openSearch() {
  showMenu(false);
  input.value = "";
  search();
  dialog.showModal();
  input.focus();
}
byId("search").onclick = openSearch;
dialog.querySelector("button").onclick = () => dialog.close();
dialog.onclick = event => { if (event.target === dialog) dialog.close(); };
input.oninput = search;
document.addEventListener("keydown", event => {
  if (event.isComposing) return;
  if (!dialog.open) {
    if (event.key === "Escape" && chapters.classList.contains("open")) {
      showMenu(false);
      menu.focus();
    }
    if (event.key === "/" || ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k")) {
      event.preventDefault();
      openSearch();
    }
    return;
  }
  if (event.key === "Enter" && event.target === input) {
    results.firstElementChild?.click();
  } else if (event.key === "ArrowDown" || event.key === "ArrowUp") {
    event.preventDefault();
    if (event.target === input) {
      (event.key === "ArrowDown" ? results.firstElementChild : results.lastElementChild)?.focus();
    } else {
      const next = event.key === "ArrowDown" ? event.target.nextElementSibling : event.target.previousElementSibling;
      (next ?? input).focus();
    }
  }
});
