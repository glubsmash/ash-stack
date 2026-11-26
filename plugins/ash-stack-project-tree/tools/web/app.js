import { Canvas, childPosition, layout, visibleNodes } from "./canvas.js";
import { buildPrompt, contextOptions, pathTo } from "./handoff.js";

const $ = selector => document.querySelector(selector);
const escape = value => String(value).replace(/[&<>"']/g, c => ({
  "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
})[c]);

const typeArt = {
  Project: ["#b79aff", '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/>'],
  Area: ["#5ee4df", '<path d="m3 8 9-5 9 5-9 5-9-5Zm0 5 9 5 9-5M3 17l9 5 9-5"/>'],
  Idea: ["#ffe36b", '<path d="M8 15a6 6 0 1 1 8 0l-1 2H9l-1-2Zm2 5h4"/>'],
  Direction: ["#ffb86b", '<path d="m5 19 14-14M8 5h11v11"/>'],
  Plan: ["#57d8ac", '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>'],
  Proposal: ["#ff9b8a", '<path d="M5 3h9l5 5v13H5zm9 0v5h5M8 13h8M8 17h6"/>'],
  Question: ["#e6a8ff", '<path d="M8 8a4 4 0 1 1 6 3.5c-1.2.8-2 1.3-2 3M12 19h.01"/>'],
  Decision: ["#84e49b", '<circle cx="12" cy="12" r="8"/><path d="m8 12 3 3 5-6"/>'],
  Task: ["#77caff", '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="m8 12 3 3 5-6"/>'],
};
const glyph = shape => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
  stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${shape}</svg>`;
const promptIcon = glyph('<path d="M4 4h16v12H9l-5 4V4Zm4 4h8m-8 4h5"/>');
const addIcon = glyph('<path d="M12 5v14M5 12h14"/>');
const typeIcon = glyph('<path d="m12 3 9 9-9 9-9-9Z"/>');

const drafts = new Map();
let state, selected, editing, promptOptions;
let all = false;
let busy = false;
let noticeTimer;
const nodeEditor = $("#node-editor");
const promptEditor = $("#handoff");
const form = $("#node-form");
const find = id => state.map.nodes.find(node => node.id === id);
const root = () => state.map.nodes.find(node => node.parent === null);
const pathText = node => pathTo(state.map, node).map(entry => entry.title).join(" › ");
const canvas = new Canvas($("#board"), $("#details"), (id, position) => save({ action: "move", id, position }));

function notice(message, error = false) {
  clearTimeout(noticeTimer);
  const banner = $("#notice");
  banner.textContent = message;
  banner.classList.toggle("error", error);
  banner.hidden = false;
  if (!error) noticeTimer = setTimeout(() => { banner.hidden = true; }, 2800);
}

async function request(command) {
  const response = await fetch("/api/map", command ? {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ revision: state.revision, ...command }),
  } : {});
  const data = await response.json();
  if (!response.ok) throw new Error(data.error);
  return data;
}

function options(values, current) {
  return values.map(value => `<option${value === current ? " selected" : ""}>${value}</option>`).join("");
}

function renderCard(card, node, active) {
  const [color, shape] = typeArt[node.type];
  if (!card.firstElementChild) {
    card.innerHTML = '<button class="node-head" type="button"></button><div class="node-controls"></div>';
  }
  card.classList.toggle("root", node.parent === null);
  card.classList.toggle("selected", active);
  const [head, controls] = card.children;
  head.setAttribute("aria-pressed", active);
  head.innerHTML = `<span class="node-meta">
      <span class="type-icon" style="--type-color:${color}">${glyph(shape)}</span>
      <span class="type">${node.type}</span><span class="status" data-status="${node.status}">${node.status}</span>
    </span>
    <strong class="node-title">${escape(node.title)}</strong>
    ${node.summary ? `<span class="summary">${escape(node.summary)}</span>` : ""}`;
  controls.hidden = !active;
  if (!active) {
    controls.replaceChildren();
    return;
  }
  controls.innerHTML = `<div class="rail" role="group" aria-label="Selected node tools">
      <button type="button" data-action="add" aria-label="Add connected branch" title="Add connected branch">${addIcon}</button>
      ${node.parent !== null ? `<label class="type-control" title="Change node type">${typeIcon}
        <select aria-label="Change node type" data-change-type>${options(state.types.filter(type => type !== "Project"), node.type)}</select>
      </label>` : ""}
      <button type="button" data-action="prompt" aria-label="Open prompt editor" title="Open prompt editor">${promptIcon}</button>
    </div>
    <div class="composer">
      <textarea rows="2" data-request aria-label="Prompt for ${escape(node.title)}" placeholder="What do you want to do?">${escape(drafts.get(node.id) ?? "")}</textarea>
      <div class="composer-actions">
        <button type="button" data-action="prompt">Review</button>
        <button type="button" class="primary" data-action="copy">Copy prompt</button>
      </div>
    </div>`;
}

function linkMarkup(link) {
  const target = escape(link.target);
  if (/^https?:\/\/[^\s]+$/i.test(link.target)) {
    return `<a href="${target}" target="_blank" rel="noopener noreferrer">${target}</a>`;
  }
  const session = link.kind === "conversation" &&
    /^codex:([a-f\d]{8}-(?:[a-f\d]{4}-){3}[a-f\d]{12})$/i.exec(link.target);
  if (session) {
    return `<span class="resume">Run in Codex CLI <code>codex resume ${session[1]}</code></span>`;
  }
  return `<span>${target}</span>`;
}

function renderDetails(node) {
  const sections = ["source", "conversation"].map(kind => {
    const links = node.links.filter(link => link.kind === kind);
    if (!links.length) return "";
    const items = links.map(link => `<li>${linkMarkup(link)}</li>`).join("");
    return `<section><h3>${kind === "source" ? "Sources" : "Conversations"}</h3><ul>${items}</ul></section>`;
  }).join("");
  $("#details").innerHTML = `
    ${node.parent === null ? "" : `<p class="crumb">${escape(pathText(find(node.parent)))}</p>`}
    <h2>${escape(node.title)}</h2>
    <div class="detail-meta"><span>${node.type}</span><span>Recorded · ${node.status}</span></div>
    ${node.summary ? `<p class="detail-text">${escape(node.summary)}</p>` : ""}
    ${node.detail ? `<section><h3>Context</h3><p class="detail-text">${escape(node.detail)}</p></section>` : ""}
    ${node.parent === null && state.map.description ? `<p class="detail-text">${escape(state.map.description)}</p>` : ""}
    ${sections}
    <div class="detail-actions">
      <button type="button" data-action="edit">Edit node</button>
      <button type="button" data-action="prompt" class="primary">New prompt</button>
    </div>`;
}

function render() {
  const visible = visibleNodes(state.map.nodes, all);
  if (!visible.some(node => node.id === selected)) selected = root().id;
  canvas.render(visible, selected, renderCard);
  $("#project-name").textContent = root().title;
  $(".product").hidden = root().title === "Project Tree";
  $("#current").setAttribute("aria-pressed", !all);
  $("#all").setAttribute("aria-pressed", all);
  $("#undo").disabled = !state.map.layoutUndo;
  renderDetails(find(selected));
}

function accept(next) {
  state = next;
  canvas.positions = layout(state.map.nodes);
}

async function load(first = false) {
  if (busy) return;
  busy = true;
  try {
    accept(await request());
    render();
    if (first) {
      canvas.fit();
      if (canvas.scale < 0.55) canvas.focus(selected);
    } else notice("Map reloaded.");
  } catch (error) {
    notice(error.message, true);
  } finally {
    busy = false;
  }
}

async function save(command, after, errorTarget) {
  if (busy || !state) return;
  busy = true;
  try {
    const result = await request(command);
    accept(result);
    if (command.action === "add") selected = result.id;
    if (!all && command.action === "edit" && !visibleNodes(state.map.nodes, false).some(node => node.id === selected)) {
      all = true;
    }
    render();
    after?.();
    notice(command.action === "tidy" ? "Layout tidied." : command.action === "undo-tidy" ? "Layout restored." : "Saved to map.");
  } catch (error) {
    if (errorTarget) errorTarget.textContent = error.message;
    else {
      render();
      notice(error.message, true);
    }
  } finally {
    busy = false;
  }
}

function editNode(add = false) {
  if (busy) return;
  const previous = find(selected);
  editing = { id: previous.id, action: add ? "add" : "edit" };
  const node = add ? { title: "", type: "Idea", status: "Open", summary: "", detail: "", links: [] } : previous;
  $("#node-heading").textContent = add ? "Add connected branch" : "Edit node";
  $("#node-path").textContent = add ? `Under ${pathText(previous)}` : pathText(previous);
  $("#editor-status").textContent = "";
  const fields = form.elements;
  fields.type.innerHTML = options(!add && node.parent === null ? ["Project"] :
    state.types.filter(type => type !== "Project"), node.type);
  fields.status.innerHTML = options(state.statuses, node.status);
  for (const key of ["title", "summary", "detail"]) fields[key].value = node[key];
  fields.sources.value = node.links.filter(link => link.kind === "source").map(link => link.target).join("\n");
  fields.conversations.value = node.links.filter(link => link.kind === "conversation").map(link => link.target).join("\n");
  nodeEditor.showModal();
}

form.addEventListener("submit", event => {
  event.preventDefault();
  const fields = Object.fromEntries(["title", "type", "status", "summary", "detail"].map(key => [key, form.elements[key].value.trim()]));
  fields.links = [["sources", "source"], ["conversations", "conversation"]].flatMap(([field, kind]) =>
    form.elements[field].value.split("\n").map(value => value.trim()).filter(Boolean).map(target => ({ kind, target })));
  const command = { ...editing, fields };
  if (command.action === "add") command.position = childPosition(canvas.positions, command.id, root().id);
  save(command, () => {
    nodeEditor.close();
    if (command.action === "add") canvas.focus(selected);
  }, $("#editor-status"));
});

function draftPrompt() {
  $("#prompt-text").value = buildPrompt(promptOptions, $("#request").value);
  $("#regenerate").hidden = true;
  $("#prompt-text").dataset.edited = "false";
}

function openPrompt() {
  const node = find(selected);
  promptOptions = contextOptions(state, node);
  $("#prompt-path").textContent = pathText(node);
  $("#request").value = drafts.get(node.id) ?? "";
  $("#copy-status").textContent = "";
  $("#context").innerHTML = promptOptions.map((option, i) =>
    `<label><input type="checkbox" value="${i}" ${option.checked !== false ? "checked" : ""}>${escape(option.label)}</label>`).join("");
  draftPrompt();
  promptEditor.showModal();
}

function updatePrompt() {
  if ($("#prompt-text").dataset.edited === "true") $("#regenerate").hidden = false;
  else draftPrompt();
}

async function copy(text, feedback, fallback) {
  try {
    await navigator.clipboard.writeText(text);
    feedback("Prompt copied.");
  } catch {
    fallback();
  }
}

$("#context").addEventListener("change", event => {
  promptOptions[Number(event.target.value)].checked = event.target.checked;
  updatePrompt();
});
$("#request").addEventListener("input", event => {
  drafts.set(selected, event.target.value);
  const field = canvas.cards.get(selected).querySelector("[data-request]");
  if (field) field.value = event.target.value;
  updatePrompt();
});
$("#prompt-text").addEventListener("input", event => { event.target.dataset.edited = "true"; });
$("#regenerate").onclick = draftPrompt;
$("#copy-prompt").onclick = () => copy($("#prompt-text").value,
  message => { $("#copy-status").textContent = message; }, () => {
    $("#prompt-text").select();
    $("#copy-status").textContent = "Prompt selected. Use your copy shortcut.";
  });

$("#board").addEventListener("click", event => {
  const head = event.target.closest(".node-head");
  if (!head) return;
  const id = head.closest(".node").dataset.id;
  if (selected === id) return;
  selected = id;
  render();
  if (event.detail === 0) canvas.focus(id);
});
$("#board").addEventListener("dblclick", event => {
  if (event.target.closest(".node-head")) editNode();
});
$("#board").addEventListener("input", event => {
  if (event.target.matches("[data-request]")) drafts.set(selected, event.target.value);
});
$("#board").addEventListener("change", event => {
  if (event.target.matches("[data-change-type]")) save({ action: "edit", id: selected, fields: { type: event.target.value } });
});

const actions = {
  edit: () => editNode(),
  add: () => editNode(true),
  prompt: openPrompt,
  copy: () => copy(buildPrompt(contextOptions(state, find(selected)), drafts.get(selected) ?? ""),
    notice, () => {
      openPrompt();
      $("#prompt-text").select();
      $("#copy-status").textContent = "Prompt selected. Use your copy shortcut.";
    }),
};
$("#workspace").addEventListener("click", event => {
  const button = event.target.closest("[data-action]");
  if (button && !busy) actions[button.dataset.action]();
});

function showAll(value) {
  if (!state || busy) return;
  all = value;
  render();
  canvas.fit();
}

$("#current").onclick = () => showAll(false);
$("#all").onclick = () => showAll(true);
$("#reload").onclick = () => load();
$("#history").onclick = () => {
  if (!state) return;
  $("#history-list").innerHTML = state.map.history.length ? `<ol>${state.map.history.map(entry =>
    `<li><strong>${escape(entry.message)}</strong><time>${escape(new Date(entry.at).toLocaleString())}</time></li>`).join("")}</ol>` :
    "<p>No node changes recorded yet.</p>";
  $("#history-dialog").showModal();
};
$("#zoom-out").onclick = () => canvas.zoom(1 / 1.2);
$("#zoom-in").onclick = () => canvas.zoom(1.2);
$("#fit").onclick = () => canvas.fit();
$("#focus").onclick = () => canvas.focus(selected);
$("#tidy").onclick = () => {
  if (state && !canvas.drag) save({
    action: "tidy", before: Object.fromEntries(canvas.positions),
    positions: Object.fromEntries(layout(state.map.nodes, false)),
  }, () => canvas.fit());
};
$("#undo").onclick = () => save({ action: "undo-tidy" }, () => canvas.fit());
const details = $("#details");
const detailsToggle = $("#toggle-details");
const compactDetails = window.matchMedia("(max-width: 780px)");
const detailsPreferenceKey = "project-tree-details";
let detailsPreference = localStorage.getItem(detailsPreferenceKey);

function syncDetails() {
  const open = detailsPreference === null ? !compactDetails.matches : detailsPreference === "open";
  details.hidden = !open;
  detailsToggle.setAttribute("aria-expanded", open);
}

detailsToggle.onclick = () => {
  detailsPreference = details.hidden ? "open" : "closed";
  localStorage.setItem(detailsPreferenceKey, detailsPreference);
  syncDetails();
};
compactDetails.addEventListener("change", syncDetails);
syncDetails();
document.querySelectorAll("[data-close]").forEach(button => {
  button.onclick = () => button.closest("dialog").close();
});

const theme = $("#theme");
theme.value = localStorage.getItem("project-tree-theme") ?? "system";
if (!theme.value) theme.value = "system";
document.documentElement.dataset.theme = theme.value;
theme.onchange = () => {
  document.documentElement.dataset.theme = theme.value;
  localStorage.setItem("project-tree-theme", theme.value);
};
load(true);
