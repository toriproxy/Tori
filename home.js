const rows = [...document.querySelectorAll(".traffic button")];
const tabs = [...document.querySelectorAll(".tabs button")];
let selection = 0;
let view = 0;

function inspect(row, tab) {
  selection = row;
  view = tab;
  tabs.forEach((item, i) => item.setAttribute("aria-pressed", String(i === tab)));
  rows.forEach((item, i) => {
    item.setAttribute("aria-pressed", String(i === row));
    const panel = document.getElementById(item.getAttribute("aria-controls"));
    panel.hidden = i !== row;
    panel.querySelectorAll("pre").forEach((pre, index) => { pre.hidden = index !== tab; });
  });
}
rows.forEach((item, i) => item.addEventListener("click", () => inspect(i, view)));
tabs.forEach((item, i) => item.addEventListener("click", () => inspect(selection, i)));

// Keep the ordinary Releases link available offline, during rate limits and before launch.
async function showDownloads() {
  const repo = "TelaproluKeerthana/Tori";
  const result = await fetch("https://api.github.com/repos/" + repo + "/releases?per_page=30", {
    credentials: "omit", referrerPolicy: "no-referrer", signal: AbortSignal.timeout(7000)
  });
  if (!result.ok) return;
  const releases = await result.json();
  const latest = releases.find(item => !item.prerelease && !item.draft);
  const description = document.getElementById("availability");
  if (!latest) {
    description.textContent = releases.length
      ? "Preview builds are available on GitHub Releases."
      : "The first desktop release is on its way. Try the sample capture above or explore the guide.";
    return;
  }
  description.textContent = "Release " + latest.tag_name + " · See GitHub Releases for all files and release notes.";
  for (const asset of latest.assets) {
    if (asset.state !== "uploaded" || !asset.size || !/\.(exe|msi|dmg)$/i.test(asset.name)) continue;
    if (!asset.browser_download_url.startsWith("https://github.com/" + repo + "/releases/download/")) continue;
    const platform = /\.dmg$/i.test(asset.name) ? "mac" : "windows";
    const link = document.createElement("a");
    link.href = asset.browser_download_url;
    link.textContent = "↓ " + asset.name;
    document.getElementById(platform).append(link);
  }
}
if (location.protocol === "https:" || location.hostname === "127.0.0.1") {
  showDownloads().catch(() => {});
}
