export function pathTo(map, node) {
  const byId = new Map(map.nodes.map(entry => [entry.id, entry]));
  const path = [];
  for (let item = node; item; item = byId.get(item.parent)) path.push(item);
  return path.reverse();
}

export function contextOptions(state, node) {
  const { map, mapPath, relativePath } = state;
  const path = pathTo(map, node);
  const titles = path.map(entry => entry.title).join(" → ");
  const parents = path.slice(0, -1);
  function describe(entry) {
    return [
      `${entry.title} (${entry.type} · recorded status: ${entry.status})`, entry.summary, entry.detail,
      ...entry.links.map(link => `${link.kind === "conversation" ? "Conversation" : "Source"}: ${link.target}`),
    ].filter(Boolean).join("\n");
  }

  const options = [
    { label: "Map and branch reference", text: `Map: ${relativePath} (project-relative)\nLocal path: ${mapPath}\nBranch ID: ${node.id}\nBranch path: ${titles}` },
    { label: "Project orientation", text: [`Project: ${path[0].title}`, map.description].filter(Boolean).join("\n") },
    { label: "Selected node and its links", text: describe(node) },
  ];
  if (parents.length) {
    options.push({ label: "Parent context", text: parents.map(describe).join("\n\n") });
  }
  const included = new Set(path.map(entry => entry.id));
  for (const entry of map.nodes) {
    if (included.has(entry.id)) continue;
    const relevant = ["Decision", "Question"].includes(entry.type) &&
      (entry.parent === node.id || (entry.parent === node.parent && node.parent !== path[0].id));
    options.push({ label: `${entry.title} · ${entry.type}`, text: describe(entry), checked: relevant });
  }
  return options;
}

export function buildPrompt(options, request) {
  return [
    "Read the current Project Tree branch if you have project access. Check current evidence before relying on recorded status. Keep decisions, proposals, and open questions distinct. Suggest specific map changes when a meaningful outcome emerges.",
    ...options.filter(option => option.checked !== false).map(option => option.text),
    `What I want to do\n${request.trim() || "[Describe the next piece of work.]"}`,
  ].join("\n\n");
}
