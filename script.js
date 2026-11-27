(() => {
  "use strict";

  const canvas = document.querySelector("#cloth-canvas");
  const context = canvas.getContext("2d");
  if (!context) return;

  const handle = document.querySelector("#cloth-handle");
  const slider = document.querySelector("#cloth-lift");
  const reset = document.querySelector("#cloth-reset");
  const width = 560;
  const height = 374;
  const columns = 32;
  const rows = 26;
  let drag = null;

  function clothPoint(u, v, lift) {
    const weight = u ** 3 * v ** 2;
    const folds = Math.sin((u * 2.1 + v * 3.8) * Math.PI);
    const drape = 21 * Math.sin(Math.PI * u) * Math.sin(Math.PI * v);
    const rise = lift * (146 * weight + 15 * folds * Math.sin(Math.PI * u) * v);

    return [
      76 + 267 * u + 139 * v - 79 * lift * weight,
      115 + 14 * u + 157 * v + drape - rise,
      rise - drape
    ];
  }

  function path(points) {
    context.beginPath();
    context.moveTo(points[0][0], points[0][1]);
    for (const [x, y] of points.slice(1)) context.lineTo(x, y);
  }

  function draw() {
    const lift = slider.valueAsNumber / 100;
    const grid = Array.from({ length: rows + 1 }, (_, row) =>
      Array.from({ length: columns + 1 }, (_, column) =>
        clothPoint(column / columns, row / rows, lift)
      )
    );
    context.clearRect(0, 0, width, height);

    const restCorner = clothPoint(1, 1, 0);
    const corner = grid[rows][columns];
    handle.style.left = `${corner[0] / width * 100}%`;
    handle.style.top = `${corner[1] / height * 100}%`;
    context.setLineDash([4, 5]);
    context.lineWidth = 1;
    context.strokeStyle = "#9e8d7c";
    path([clothPoint(0, 0, 0), clothPoint(1, 0, 0), restCorner, clothPoint(0, 1, 0), clothPoint(0, 0, 0)]);
    context.stroke();
    path([restCorner, corner]);
    context.stroke();
    context.setLineDash([]);

    for (let row = 0; row < rows; row += 1) {
      for (let col = 0; col < columns; col += 1) {
        const upper = grid[row][col];
        const right = grid[row][col + 1];
        const lower = grid[row + 1][col];
        const diagonal = grid[row + 1][col + 1];
        const slope = (right[2] - upper[2]) * 0.7 - (lower[2] - upper[2]) * 0.55;
        const lightness = 67 + 21 * Math.tanh(slope / 6);
        context.fillStyle = `hsl(20 43% ${lightness}%)`;
        context.strokeStyle = context.fillStyle;
        context.lineWidth = 0.8;
        path([upper, right, diagonal, lower]);
        context.closePath();
        context.fill();
        context.stroke();
      }
    }

    context.strokeStyle = "#713c2b";
    context.globalAlpha = 0.37;
    context.lineWidth = 0.8;
    for (let row = 0; row <= rows; row += 2) {
      path(grid[row]);
      context.stroke();
    }
    for (let col = 0; col <= columns; col += 2) {
      path(grid.map((row) => row[col]));
      context.stroke();
    }
    context.globalAlpha = 1;
    context.strokeStyle = "#673c2e";
    context.lineWidth = 1.4;
    path([
      ...grid[0],
      ...grid.slice(1).map((row) => row[columns]),
      ...grid[rows].slice(0, -1).reverse(),
      ...grid.slice(1, -1).reverse().map((row) => row[0])
    ]);
    context.closePath();
    context.stroke();

    context.beginPath();
    context.arc(corner[0], corner[1], 10, 0, Math.PI * 2);
    context.fillStyle = "#faf6ee";
    context.fill();
    context.stroke();
    context.beginPath();
    context.arc(corner[0], corner[1], 3.5, 0, Math.PI * 2);
    context.fillStyle = "#793d2a";
    context.fill();
  }

  function resize() {
    const bounds = canvas.getBoundingClientRect();
    const ratio = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(bounds.width * ratio);
    canvas.height = Math.round(bounds.height * ratio);
    context.setTransform(canvas.width / width, 0, 0, canvas.height / height, 0, 0);
    draw();
  }

  function pointerPosition(event) {
    const bounds = canvas.getBoundingClientRect();
    return [(event.clientX - bounds.left) * width / bounds.width, (event.clientY - bounds.top) * height / bounds.height];
  }

  handle.addEventListener("pointerdown", (event) => {
    if (!event.isPrimary || event.button !== 0) return;
    const [x, y] = pointerPosition(event);
    drag = { id: event.pointerId, x, y, start: slider.valueAsNumber };
    handle.setPointerCapture(event.pointerId);
    handle.classList.add("is-dragging");
  });

  handle.addEventListener("pointermove", (event) => {
    if (!drag || drag.id !== event.pointerId) return;
    const [x, y] = pointerPosition(event);
    // Project pointer movement onto the corner's path between the two endpoints.
    const [startX, startY] = clothPoint(1, 1, 0);
    const [endX, endY] = clothPoint(1, 1, 1);
    const dx = endX - startX;
    const dy = endY - startY;
    const delta = ((x - drag.x) * dx + (y - drag.y) * dy) / (dx * dx + dy * dy);
    slider.value = String(Math.round(Math.max(0, Math.min(100, drag.start + delta * 100))));
    draw();
  });

  handle.addEventListener("lostpointercapture", () => {
    drag = null;
    handle.classList.remove("is-dragging");
  });

  slider.addEventListener("input", draw);
  reset.addEventListener("click", () => {
    slider.value = slider.defaultValue;
    draw();
  });

  canvas.hidden = false;
  handle.hidden = false;
  document.querySelector("#cloth-fallback").hidden = true;
  document.querySelector("#cloth-controls").hidden = false;
  document.querySelector("#cloth-hint").hidden = false;
  resize();
  new ResizeObserver(resize).observe(canvas);
})();
