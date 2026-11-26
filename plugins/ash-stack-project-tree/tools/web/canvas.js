const SVG = "http://www.w3.org/2000/svg";
const WIDTH = 236;
const COLUMN = 350;
const ROW = 240;

export function layout(nodes, useSaved = true) {
  const root = nodes.find(node => node.parent === null);
  const children = new Map(nodes.map(node => [node.id, []]));
  for (const node of nodes) {
    if (node.parent !== null) children.get(node.parent).push(node);
  }
  const positions = new Map([[root.id, { x: 0, y: 0 }]]);
  const sides = [[], []];
  const branches = children.get(root.id);
  branches.forEach((node, i) => {
    const side = useSaved && node.position && node.position.x !== (root.position?.x ?? 0)
      ? Number(node.position.x < (root.position?.x ?? 0))
      : i % 2;
    sides[side].push(node);
  });

  sides.forEach((branches, side) => {
    let row = 0;
    const placed = [];
    function place(node, depth) {
      const rows = children.get(node.id).map(child => place(child, depth + 1));
      const y = rows.length ? (rows[0] + rows.at(-1)) / 2 : row++ * ROW;
      const position = { x: (side === 0 ? 1 : -1) * depth * COLUMN, y };
      placed.push(position);
      positions.set(node.id, position);
      return y;
    }
    branches.forEach(node => place(node, 1));
    placed.forEach(position => { position.y -= (row - 1) * ROW / 2; });
  });

  if (useSaved) {
    for (const node of nodes) {
      if (node.position) positions.set(node.id, { ...node.position });
    }
    for (const node of nodes) {
      if (node.parent === null || node.position) continue;
      const position = positions.get(node.id);
      const parent = nodes.find(item => item.id === node.parent);
      if (parent.position || hasNeighbor(positions, position, node.id)) {
        positions.set(node.id, childPosition(positions, node.parent, root.id, node.id));
      }
    }
  }
  return positions;
}

function hasNeighbor(positions, position, exclude) {
  return [...positions].some(([id, other]) => id !== exclude &&
    Math.abs(position.x - other.x) < WIDTH + 40 && Math.abs(position.y - other.y) < ROW);
}

export function childPosition(positions, parentId, rootId, exclude) {
  const parent = positions.get(parentId);
  const root = positions.get(rootId);
  const direction = parent.x < root.x ? -1 : 1;
  const position = { x: Math.round(parent.x + direction * COLUMN), y: Math.round(parent.y) };
  while (hasNeighbor(positions, position, exclude)) position.y += ROW;
  return position;
}

export function visibleNodes(nodes, showAll) {
  if (showAll) return nodes;
  const byId = new Map(nodes.map(node => [node.id, node]));
  const visible = new Set();
  for (const node of nodes) {
    if (node.parent !== null && ["Done", "Parked"].includes(node.status)) continue;
    for (let item = node; item && !visible.has(item.id); item = byId.get(item.parent)) {
      visible.add(item.id);
    }
  }
  return nodes.filter(node => visible.has(node.id));
}

export class Canvas {
  positions = new Map();
  cards = new Map();
  pan = { x: 0, y: 0 };
  scale = 1;
  drag = null;

  constructor(board, details, move) {
    this.board = board;
    this.details = details;
    this.world = board.querySelector(".world");
    this.edges = board.querySelector(".edges");
    this.container = board.querySelector(".cards");
    this.move = move;
    this.observer = new ResizeObserver(() => this.draw());
    this.observer.observe(board);
    board.addEventListener("pointerdown", event => this.down(event));
    board.addEventListener("pointermove", event => this.motion(event));
    board.addEventListener("pointerup", event => this.release(event));
    board.addEventListener("pointercancel", event => this.release(event));
    board.addEventListener("pointerleave", event => {
      if (!this.dragged && this.drag?.pointer === event.pointerId) this.drag = null;
    });
    board.addEventListener("click", event => {
      if (this.dragged && event.detail) event.stopPropagation();
    }, true);
    board.addEventListener("wheel", event => {
      if (event.target.closest("textarea, input, select")) return;
      event.preventDefault();
      const bounds = board.getBoundingClientRect();
      this.zoom(event.deltaY < 0 ? 1.12 : 1 / 1.12, event.clientX - bounds.left, event.clientY - bounds.top);
    }, { passive: false });
  }

  render(nodes, selected, drawCard) {
    this.nodes = nodes;
    this.selected = selected;
    const ids = new Set(nodes.map(node => node.id));
    for (const [id, card] of this.cards) {
      if (ids.has(id)) continue;
      this.observer.unobserve(card);
      card.remove();
      this.cards.delete(id);
    }
    for (const node of nodes) {
      let card = this.cards.get(node.id);
      if (!card) {
        card = document.createElement("article");
        card.className = "node";
        card.dataset.id = node.id;
        this.cards.set(node.id, card);
        this.container.append(card);
        this.observer.observe(card);
      }
      drawCard(card, node, node.id === selected);
      this.place(node.id);
    }
    this.draw();
  }

  place(id) {
    const card = this.cards.get(id);
    const { x, y } = this.positions.get(id);
    card.style.left = `${x}px`;
    card.style.top = `${y}px`;
  }

  draw() {
    if (!this.nodes) return;
    const lines = [];
    for (const node of this.nodes) {
      const parent = this.cards.get(node.parent);
      if (!parent) continue;
      const card = this.cards.get(node.id);
      const start = this.positions.get(node.parent);
      const end = this.positions.get(node.id);
      const left = end.x < start.x;
      const x1 = start.x + (left ? 0 : parent.offsetWidth);
      const x2 = end.x + (left ? card.offsetWidth : 0);
      const y1 = start.y + parent.querySelector(".node-head").offsetHeight / 2;
      const y2 = end.y + card.querySelector(".node-head").offsetHeight / 2;
      const curve = Math.max(45, Math.abs(x2 - x1) * 0.55) * (left ? -1 : 1);
      const path = document.createElementNS(SVG, "path");
      path.setAttribute("d", `M ${x1} ${y1} C ${x1 + curve} ${y1}, ${x2 - curve} ${y2}, ${x2} ${y2}`);
      path.classList.toggle("active", [node.id, node.parent].includes(this.selected));
      lines.push(path);
    }
    this.edges.replaceChildren(...lines);
  }

  transform() {
    this.world.style.transform = `translate(${this.pan.x}px, ${this.pan.y}px) scale(${this.scale})`;
    document.querySelector("#zoom-level").textContent = `${Math.round(this.scale * 100)}%`;
  }

  zoom(factor, x = this.board.clientWidth / 2, y = this.board.clientHeight / 2) {
    const scale = Math.min(2, Math.max(0.01, this.scale * factor));
    this.pan = {
      x: x - (x - this.pan.x) * scale / this.scale,
      y: y - (y - this.pan.y) * scale / this.scale,
    };
    this.scale = scale;
    this.transform();
  }

  frame(cards, maximum) {
    if (!cards.length) return;
    const bounds = cards.map(([id, card]) => {
      const { x, y } = this.positions.get(id);
      return { left: x - (id === this.selected ? 53 : 0), top: y,
        right: x + card.offsetWidth, bottom: y + card.offsetHeight };
    });
    const left = Math.min(...bounds.map(item => item.left));
    const right = Math.max(...bounds.map(item => item.right));
    const top = Math.min(...bounds.map(item => item.top));
    const bottom = Math.max(...bounds.map(item => item.bottom));
    const board = this.board.getBoundingClientRect();
    const panel = this.details.getBoundingClientRect();
    let { width, height } = board;
    if (panel.width && panel.height) {
      // Frame cards in the larger clear region beside or above the floating panel.
      const beside = panel.left - board.left;
      const above = panel.top - board.top;
      if (beside * height >= above * width) width = beside;
      else height = above;
    }
    this.scale = Math.max(0.01, Math.min(maximum, (width - 32) / (right - left), (height - 40) / (bottom - top)));
    this.pan = {
      x: width / 2 - (left + right) * this.scale / 2,
      y: height / 2 - (top + bottom) * this.scale / 2,
    };
    this.transform();
  }

  fit() {
    this.frame([...this.cards], 1);
  }

  focus(id) {
    const card = this.cards.get(id);
    if (card) this.frame([[id, card]], 1);
  }

  down(event) {
    if (this.drag || event.button !== 0) return;
    this.dragged = false;
    if (event.target.closest("input, select, textarea, .node-controls")) return;
    const id = event.target.closest(".node")?.dataset.id;
    this.drag = {
      id, pointer: event.pointerId, startX: event.clientX, startY: event.clientY,
      start: { ...(id ? this.positions.get(id) : this.pan) },
    };
  }

  motion(event) {
    const drag = this.drag;
    if (!drag || drag.pointer !== event.pointerId) return;
    const dx = event.clientX - drag.startX;
    const dy = event.clientY - drag.startY;
    if (!this.dragged) {
      if (Math.hypot(dx, dy) < 4) return;
      this.dragged = true;
      this.board.setPointerCapture(event.pointerId);
      this.board.classList.add("dragging");
    }
    if (drag.id) {
      this.positions.set(drag.id, { x: drag.start.x + dx / this.scale, y: drag.start.y + dy / this.scale });
      this.place(drag.id);
      this.draw();
    } else {
      this.pan = { x: drag.start.x + dx, y: drag.start.y + dy };
      this.transform();
    }
  }

  release(event) {
    const drag = this.drag;
    if (!drag || drag.pointer !== event.pointerId) return;
    this.drag = null;
    this.board.classList.remove("dragging");
    if (!this.dragged || !drag.id) return;
    const { x, y } = this.positions.get(drag.id);
    this.positions.set(drag.id, drag.start);
    this.place(drag.id);
    this.draw();
    if (event.type !== "pointercancel") this.move(drag.id, { x: Math.round(x), y: Math.round(y) });
  }
}
