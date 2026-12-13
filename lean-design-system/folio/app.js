"use strict";
const byId = id => document.getElementById(id);
const rules = window.FOLIO_ACTIONS;
const books = [
  ["Orbital Studies", "Noa Bell", "available"],
  ["The Quiet Grid", "Luc Martel", "borrowed"],
  ["River Index", "Yuri Lowe", "unavailable"],
  ["Paper Cities", "Nadia Kline", "available"],
  ["After Image", "Rosa Ellis", "available"],
  ["Soft Geometry", "Emil Park", "available"]
].map(([title, author, state], id) => ({id, title, author, state}));
const samples = Object.keys(rules).map((state, id) => ({id, title:"Sample " + (id+1), state}));
const statusText = {available:"Available", borrowed:"On your shelf", unavailable:"On loan"};
let filter = "all", timer;

function cover(id) {
  // Decorative plates use their own inks and never convey state.
  const plates = [
    ["#ff632f", "#241a20", Array.from({length:11}, (_,i) =>
      `<ellipse cx="160" cy="111" rx="149" ry="44" transform="rotate(${i*8-40} 160 111)" />`).join("")],
    ["#2b43cb", "#f7eac9", Array.from({length:12}, (_,i) =>
      `<rect x="${i*10-5}" y="${i*6-8}" width="190" height="164" rx="80"/>`).join("")],
    ["#c3d759", "#243a2a", Array.from({length:15}, (_,i) =>
      `<path d="M-25 ${i*15-28} q91 -107 170 20t200 0"/>`).join("")],
    ["#472237", "#f7b6d2", '<path d="M-10 220 65 0l30 220L135 0l35 220L255 0l-20 220L330 0" stroke-width="36"/>'],
    ["#fed053", "#dd462b", '<circle cx="200" cy="140" r="77" stroke-width="68"/><circle cx="86" cy="48" r="40" stroke-width="26"/>'],
    ["#bea8fe", "#1a1b29", Array.from({length:12}, (_,i) =>
      `<rect x="51" y="12" width="216" height="196" transform="rotate(${i*7} 160 110)" />`).join("")]
  ];
  const [ink, line, paths] = plates[id];
  return `<svg class="art" viewBox="0 0 320 220" aria-hidden="true"><rect width="320" height="220" fill="${ink}"/><g stroke="${line}" stroke-width="4" fill="none">${paths}</g></svg>`;
}

function controls(book, demo) {
  const box = document.createElement("div");
  box.className = "actions";
  const tag = document.createElement("span");
  tag.className = "status";
  tag.dataset.state = book.state;
  tag.textContent = statusText[book.state];
  const rule = rules[book.state];
  const button = document.createElement("button");
  button.id = (demo ? "sample" : "book") + book.id;
  button.textContent = rule.label;
  button.setAttribute("aria-label", rule.label + " " + book.title);
  button.disabled = rule.next === null;
  if (book.state === "borrowed") button.className = "outline";
  button.onclick = () => {
    if (rule.next === null) return;
    byId("prompt").textContent = rule.label + " “" + book.title + "”?";
    byId("description").textContent = book.state === "available"
      ? "This copy will appear in your loans until you return it or reload."
      : "This copy will be available to borrow again.";
    if (demo) byId("description").textContent = "Only this sample will change.";
    byId("confirm").textContent = rule.label;
    byId("confirm").onclick = () => {
      byId("confirmDialog").close();
      book.state = rule.next;
      if (demo) drawSamples(); else draw();
      (byId(button.id) || document.querySelector(".filters [aria-pressed=true]")).focus();
      clearTimeout(timer);
      byId("message").textContent = book.title + " · " + statusText[book.state];
      timer = setTimeout(() => byId("message").textContent = "", 2400);
    };
    byId("confirmDialog").showModal();
  };
  box.append(tag,button);
  return box;
}

function draw() {
  const query = byId("query").value.trim().toLowerCase();
  const matches = books.filter(book =>
    (filter === "all" || book.state === filter) &&
    (book.title+" "+book.author).toLowerCase().includes(query));
  byId("results").replaceChildren(...matches.map(book => {
    const card = document.createElement("article");
    card.innerHTML = cover(book.id) + `<h2>${book.title}</h2><p>${book.author}</p>`;
    card.append(controls(book,false));
    return card;
  }));
  byId("empty").hidden = matches.length > 0;
  byId("count").textContent = matches.length + (matches.length === 1 ? " title" : " titles");
  document.querySelectorAll("[data-filter]").forEach(b =>
    b.setAttribute("aria-pressed", b.dataset.filter === filter));
}

function drawSamples() {
  byId("samples").replaceChildren(...samples.map(item => {
    const box = document.createElement("div");
    box.className = "example";
    box.append(item.title,controls(item,true));
    return box;
  }));
}
function palette() {
  const css = getComputedStyle(document.documentElement);
  byId("palette").innerHTML = ["background","surface","text","muted","accent","inverse","border"].map(name =>
    `<div><b style="background:var(--${name})"></b>${name}<br>${css.getPropertyValue("--"+name)}</div>`).join("");
}
byId("scale").innerHTML = [4,8,12,16,24,32,48,64].map(step =>
  `<div><b style="width:var(--space-${step})"></b>${step}</div>`).join("");
byId("theme").onclick = () => {
  const dark = document.documentElement.dataset.theme !== "dark";
  document.documentElement.dataset.theme = dark ? "dark" : "light";
  byId("theme").setAttribute("aria-pressed",dark);
  palette();
};
function view(kit) {
  byId("system").hidden = !kit;
  byId("library").hidden = kit;
  byId("shelf").setAttribute("aria-pressed",!kit);
  byId("kit").setAttribute("aria-pressed",kit);
}
byId("kit").onclick = () => view(true);
byId("shelf").onclick = () => view(false);
byId("explore").onclick = () => { view(false); byId("shelf").focus(); };
byId("cancel").onclick = () => byId("confirmDialog").close();
byId("query").oninput = draw;
byId("reset").onclick = () => { byId("query").value = ""; filter = "all"; draw(); byId("query").focus(); };
document.querySelectorAll("[data-filter]").forEach(b =>
  b.onclick = () => { filter = b.dataset.filter; draw(); });
draw();
drawSamples();
palette();
