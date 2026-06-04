from flask import Flask, jsonify, request, render_template_string
import random
import math
import hashlib
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder=os.path.join(BASE_DIR, 'templates'),
                      static_folder=os.path.join(BASE_DIR, 'static'))

PRESETS = {
    "barnsley_fern": {
        "id": "barnsley_fern",
        "name": "Barnsley Fern",
        "category": "fern",
        "description": "Michael Barnsley's classic IFS fern from Fractals Everywhere (1988). Four affine transforms model stem, leaflets, and frond.",
        "color": "#4ade80",
        "iterations": 100000,
        "author": "system",
        "created_at": "2024-01-01T00:00:00",
        "transformations": [
            {"a": 0.0,  "b": 0.0,   "c": 0.0,  "d": 0.16, "e": 0.0, "f": 0.0, "probability": 0.01},
            {"a": 0.85, "b": 0.04,  "c": -0.04,"d": 0.85, "e": 0.0, "f": 1.6, "probability": 0.85},
            {"a": 0.2,  "b": -0.26, "c": 0.23, "d": 0.22, "e": 0.0, "f": 1.6, "probability": 0.07},
            {"a": -0.15,"b": 0.28,  "c": 0.26, "d": 0.24, "e": 0.0, "f": 0.44,"probability": 0.07}
        ]
    },
    "cyclosorus_fern": {
        "id": "cyclosorus_fern",
        "name": "Cyclosorus Fern",
        "category": "fern",
        "description": "A thicker, marsh-loving fern variant with broader leaflets.",
        "color": "#22c55e",
        "iterations": 100000,
        "author": "system",
        "created_at": "2024-01-01T00:00:00",
        "transformations": [
            {"a": 0.0,    "b": 0.0,    "c": 0.0,    "d": 0.25,  "e": 0.0,    "f": -0.4, "probability": 0.02},
            {"a": 0.95,   "b": 0.005,  "c": -0.005, "d": 0.93,  "e": -0.002, "f": 0.5,  "probability": 0.84},
            {"a": 0.035,  "b": -0.2,   "c": 0.16,   "d": 0.04,  "e": -0.09,  "f": 0.02, "probability": 0.07},
            {"a": -0.04,  "b": 0.2,    "c": 0.16,   "d": 0.04,  "e": 0.083,  "f": 0.12, "probability": 0.07}
        ]
    },
    "pine_tree": {
        "id": "pine_tree",
        "name": "Pine Tree",
        "category": "tree",
        "description": "Conifer-like branching pattern with vertical trunk.",
        "color": "#16a34a",
        "iterations": 80000,
        "author": "system",
        "created_at": "2024-01-01T00:00:00",
        "transformations": [
            {"a": 0.0,  "b": 0.0,  "c": 0.0,  "d": 0.5,  "e": 0.0,  "f": 0.0, "probability": 0.05},
            {"a": 0.42, "b": -0.42,"c": 0.42, "d": 0.42, "e": 0.0,  "f": 0.2, "probability": 0.4},
            {"a": 0.42, "b": 0.42, "c": -0.42,"d": 0.42, "e": 0.0,  "f": 0.2, "probability": 0.4},
            {"a": 0.1,  "b": 0.0,  "c": 0.0,  "d": 0.1,  "e": 0.0,  "f": 0.2, "probability": 0.15}
        ]
    },
    "maple_tree": {
        "id": "maple_tree",
        "name": "Maple Tree",
        "category": "tree",
        "description": "Broadleaf canopy with asymmetric branches.",
        "color": "#dc2626",
        "iterations": 80000,
        "author": "system",
        "created_at": "2024-01-01T00:00:00",
        "transformations": [
            {"a": 0.05, "b": 0.0,  "c": 0.0,  "d": 0.6,  "e": 0.0,  "f": 0.0,  "probability": 0.1},
            {"a": 0.55, "b": -0.35,"c": 0.35, "d": 0.55, "e": 0.0,  "f": 0.4,  "probability": 0.35},
            {"a": 0.55, "b": 0.35, "c": -0.35,"d": 0.55, "e": 0.0,  "f": 0.4,  "probability": 0.35},
            {"a": 0.4,  "b": 0.0,  "c": 0.0,  "d": 0.4,  "e": 0.0,  "f": 0.8,  "probability": 0.2}
        ]
    },
    "dragon_curve": {
        "id": "dragon_curve",
        "name": "Dragon Curve",
        "category": "spiral",
        "description": "Heighway dragon - a self-similar fractal curve.",
        "color": "#f59e0b",
        "iterations": 60000,
        "author": "system",
        "created_at": "2024-01-01T00:00:00",
        "transformations": [
            {"a": 0.5, "b": -0.5, "c": 0.5, "d": 0.5,  "e": 0.0, "f": 0.0, "probability": 0.5},
            {"a": -0.5,"b": -0.5, "c": 0.5, "d": -0.5, "e": 1.0, "f": 0.0, "probability": 0.5}
        ]
    },
    "golden_spiral": {
        "id": "golden_spiral",
        "name": "Golden Spiral",
        "category": "spiral",
        "description": "Logarithmic spiral approximating phi ratio growth.",
        "color": "#eab308",
        "iterations": 70000,
        "author": "system",
        "created_at": "2024-01-01T00:00:00",
        "transformations": [
            {"a": 0.85, "b": -0.45,"c": 0.45, "d": 0.85, "e": 0.0, "f": 0.0, "probability": 0.92},
            {"a": 0.1,  "b": 0.0,  "c": 0.0,  "d": 0.1,  "e": 0.0, "f": 0.0, "probability": 0.08}
        ]
    },
    "koch_snowflake": {
        "id": "koch_snowflake",
        "name": "Koch Snowflake",
        "category": "snowflake",
        "description": "Triangular von Koch curve, a classic boundary fractal.",
        "color": "#67e8f9",
        "iterations": 80000,
        "author": "system",
        "created_at": "2024-01-01T00:00:00",
        "transformations": [
            {"a": 0.333, "b": 0.0,    "c": 0.0,    "d": 0.333, "e": 0.0,   "f": 0.0,  "probability": 0.25},
            {"a": 0.167, "b": -0.289, "c": 0.289,  "d": 0.167, "e": 0.333, "f": 0.0,  "probability": 0.25},
            {"a": 0.167, "b": 0.289,  "c": -0.289, "d": 0.167, "e": 0.5,   "f": 0.289,"probability": 0.25},
            {"a": 0.333, "b": 0.0,    "c": 0.0,    "d": 0.333, "e": 0.667, "f": 0.0,  "probability": 0.25}
        ]
    },
    "sierpinski_triangle": {
        "id": "sierpinski_triangle",
        "name": "Sierpinski Triangle",
        "category": "snowflake",
        "description": "Iconic self-similar triangle by Wacław Sierpiński (1915).",
        "color": "#a78bfa",
        "iterations": 70000,
        "author": "system",
        "created_at": "2024-01-01T00:00:00",
        "transformations": [
            {"a": 0.5, "b": 0.0, "c": 0.0, "d": 0.5, "e": 0.0,  "f": 0.0, "probability": 0.333},
            {"a": 0.5, "b": 0.0, "c": 0.0, "d": 0.5, "e": 0.5,  "f": 0.0, "probability": 0.333},
            {"a": 0.5, "b": 0.0, "c": 0.0, "d": 0.5, "e": 0.25, "f": 0.5, "probability": 0.334}
        ]
    },
    "crystal_flake": {
        "id": "crystal_flake",
        "name": "Crystal Flake",
        "category": "snowflake",
        "description": "Six-fold symmetric crystal lattice fractal.",
        "color": "#bae6fd",
        "iterations": 80000,
        "author": "system",
        "created_at": "2024-01-01T00:00:00",
        "transformations": [
            {"a": 0.255, "b": 0.0,   "c": 0.0,   "d": 0.255, "e": 0.3726, "f": 0.6714, "probability": 0.2},
            {"a": 0.255, "b": 0.0,   "c": 0.0,   "d": 0.255, "e": 0.1146, "f": 0.2232, "probability": 0.2},
            {"a": 0.255, "b": 0.0,   "c": 0.0,   "d": 0.255, "e": 0.6306, "f": 0.2232, "probability": 0.2},
            {"a": 0.37,  "b": -0.642,"c": 0.642, "d": 0.37,  "e": 0.6356, "f": -0.0061,"probability": 0.4}
        ]
    },
    "weeping_willow": {
        "id": "weeping_willow",
        "name": "Weeping Willow",
        "category": "tree",
        "description": "Drooping branches that cascade downward like a willow.",
        "color": "#84cc16",
        "iterations": 90000,
        "author": "system",
        "created_at": "2024-01-01T00:00:00",
        "transformations": [
            {"a": 0.05, "b": 0.0,  "c": 0.0,  "d": 0.6,  "e": 0.0,  "f": 0.0, "probability": 0.1},
            {"a": 0.05, "b": 0.0,  "c": 0.0,  "d": -0.5, "e": 0.0,  "f": 1.0, "probability": 0.1},
            {"a": 0.46, "b": -0.32,"c": 0.39, "d": 0.38, "e": 0.0,  "f": 0.6, "probability": 0.4},
            {"a": 0.47, "b": 0.15, "c": -0.15,"d": 0.42, "e": 0.0,  "f": 1.1, "probability": 0.4}
        ]
    }
}

SAVED_FRACTALS = {}


@app.route("/")
def index():
    return render_template_string(INDEX_HTML)


@app.route("/api/presets")
def get_presets():
    return jsonify({"presets": list(PRESETS.values())})


@app.route("/api/presets/<preset_id>")
def get_preset(preset_id):
    p = PRESETS.get(preset_id)
    if not p:
        return jsonify({"error": "not found"}), 404
    return jsonify(p)


@app.route("/api/compute", methods=["POST"])
def compute():
    data = request.get_json() or {}
    transforms = data.get("transformations", [])
    iterations = int(data.get("iterations", 50000))
    iterations = max(100, min(500000, iterations))
    seed = data.get("seed")
    rng = random.Random(seed) if seed is not None else random.Random()

    if not transforms:
        return jsonify({"points": [], "bounds": {"xmin":0,"xmax":1,"ymin":0,"ymax":1}, "point_count": 0})

    # normalize probabilities
    total_p = sum(max(0.0, t.get("probability", 0)) for t in transforms) or 1.0
    cum = []
    acc = 0.0
    for t in transforms:
        acc += max(0.0, t.get("probability", 0)) / total_p
        cum.append(acc)

    x, y = 0.0, 0.0
    points = []
    xmin = ymin = float("inf")
    xmax = ymax = float("-inf")

    for i in range(iterations):
        r = rng.random()
        idx = 0
        for j, c in enumerate(cum):
            if r <= c:
                idx = j
                break
        t = transforms[idx]
        nx = t["a"]*x + t["b"]*y + t["e"]
        ny = t["c"]*x + t["d"]*y + t["f"]
        x, y = nx, ny
        if i > 20:  # discard burn-in
            points.append([round(x, 4), round(y, 4)])
            if x < xmin: xmin = x
            if x > xmax: xmax = x
            if y < ymin: ymin = y
            if y > ymax: ymax = y

    if not points:
        bounds = {"xmin":0,"xmax":1,"ymin":0,"ymax":1}
    else:
        bounds = {"xmin": xmin, "xmax": xmax, "ymin": ymin, "ymax": ymax}

    return jsonify({"points": points, "bounds": bounds, "point_count": len(points)})


@app.route("/api/mutate", methods=["POST"])
def mutate():
    data = request.get_json() or {}
    transforms = [dict(t) for t in data.get("transformations", [])]
    strength = float(data.get("mutation_strength", 0.1))
    rate = float(data.get("mutation_rate", 0.3))
    seed = data.get("seed")
    rng = random.Random(seed) if seed is not None else random.Random()
    log = []
    fields = ["a", "b", "c", "d", "e", "f"]
    for i, t in enumerate(transforms):
        for fld in fields:
            if rng.random() < rate:
                delta = rng.uniform(-strength, strength)
                t[fld] = round(t.get(fld, 0) + delta, 4)
                log.append({"index": i, "field": fld, "delta": round(delta, 4)})
        if rng.random() < rate:
            delta = rng.uniform(-strength*0.5, strength*0.5)
            t["probability"] = max(0.001, round(t.get("probability", 0.1) + delta, 4))
            log.append({"index": i, "field": "probability", "delta": round(delta, 4)})
    # renormalize
    s = sum(t["probability"] for t in transforms) or 1.0
    for t in transforms:
        t["probability"] = round(t["probability"]/s, 4)
    return jsonify({"transformations": transforms, "mutation_log": log})


@app.route("/api/save", methods=["POST"])
def save():
    data = request.get_json() or {}
    h = hashlib.md5((data.get("name","") + str(datetime.now())).encode()).hexdigest()[:6]
    fid = f"custom_{h}"
    fractal = {
        "id": fid,
        "name": data.get("name", "Untitled"),
        "category": data.get("category", "custom"),
        "color": data.get("color", "#4ade80"),
        "iterations": int(data.get("iterations", 50000)),
        "transformations": data.get("transformations", []),
        "author": data.get("author", "anonymous"),
        "created_at": datetime.now().isoformat()
    }
    SAVED_FRACTALS[fid] = fractal
    return jsonify({"id": fid, "saved": True, "created_at": fractal["created_at"]})


@app.route("/api/gallery")
def gallery():
    category = request.args.get("category")
    items = list(SAVED_FRACTALS.values())
    if category and category != "all":
        items = [f for f in items if f["category"] == category]
    return jsonify({"fractals": items, "count": len(items)})


@app.route("/api/gallery/<fid>", methods=["DELETE"])
def delete_fractal(fid):
    if fid in SAVED_FRACTALS:
        del SAVED_FRACTALS[fid]
        return jsonify({"deleted": True, "id": fid})
    return jsonify({"deleted": False, "error": "not found"}), 404


INDEX_HTML = r"""<!doctype html>
<html lang="en" data-bs-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>🌿 FractalFernery</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root {
  --bg: #0a0f0a;
  --surface: #131a14;
  --surface-2: #1a241c;
  --accent: #4ade80;
  --accent-2: #22c55e;
  --text: #e6f4ea;
  --muted: #7a8a7d;
  --border: #1f2a22;
}
* { box-sizing: border-box; }
body {
  font-family: 'Inter', sans-serif;
  background: radial-gradient(ellipse at top, #112016 0%, var(--bg) 60%);
  color: var(--text);
  min-height: 100vh;
}
.navbar-dark-custom {
  background: linear-gradient(90deg, #0f1d13 0%, #16271a 100%);
  border-bottom: 1px solid var(--border);
  backdrop-filter: blur(10px);
  position: sticky; top: 0; z-index: 100;
}
.brand {
  font-weight: 700; font-size: 1.3rem;
  background: linear-gradient(90deg, #4ade80, #a7f3d0);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.nav-link-custom {
  color: var(--muted); margin: 0 0.5rem; cursor: pointer;
  transition: all 0.2s ease; font-weight: 500;
}
.nav-link-custom:hover, .nav-link-custom.active { color: var(--accent); }
.btn-accent {
  background: linear-gradient(90deg, var(--accent-2), var(--accent));
  color: #052e14; border: none; font-weight: 600;
  transition: all 0.2s ease;
}
.btn-accent:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(74,222,128,0.3); color:#052e14; }
.card-custom {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: 12px; transition: all 0.2s ease;
}
.card-custom:hover { transform: translateY(-2px); border-color: var(--accent); }
.sidebar {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: 12px; padding: 1rem; max-height: calc(100vh - 120px);
  overflow-y: auto;
}
.sidebar::-webkit-scrollbar { width: 6px; }
.sidebar::-webkit-scrollbar-thumb { background: var(--accent-2); border-radius: 3px; }
.transform-card {
  background: var(--surface-2); border-radius: 8px; padding: 0.75rem;
  margin-bottom: 0.5rem; border: 1px solid var(--border);
}
.transform-card .form-control, .transform-card .form-select {
  background: #0e1610; border-color: var(--border); color: var(--text);
  font-size: 0.85rem;
}
.transform-card input[type=number] { padding: 2px 6px; }
.matrix-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 4px; }
.canvas-wrap {
  position: relative; background: #050a06; border-radius: 12px;
  border: 1px solid var(--border); overflow: hidden;
  box-shadow: 0 10px 40px rgba(0,0,0,0.4);
}
canvas#fractalCanvas { display: block; width: 100%; height: auto; }
.iter-badge {
  position: absolute; top: 10px; left: 10px;
  background: rgba(13,23,15,0.85); padding: 6px 12px;
  border-radius: 20px; font-size: 0.85rem; color: var(--accent);
  border: 1px solid var(--border); font-weight: 500;
}
.controls-row {
  display: flex; gap: 8px; flex-wrap: wrap;
  align-items: center; margin-top: 12px;
}
.form-label-sm { font-size: 0.75rem; color: var(--muted); margin-bottom: 2px; }
.section { display: none; }
.section.active { display: block; }
.preset-thumb {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: 12px; padding: 10px; cursor: pointer;
  transition: all 0.2s ease;
}
.preset-thumb:hover { transform: translateY(-3px); border-color: var(--accent); box-shadow: 0 8px 24px rgba(74,222,128,0.15); }
.preset-thumb canvas { width: 100%; background: #050a06; border-radius: 8px; }
.badge-cat {
  background: var(--surface-2); color: var(--accent);
  border: 1px solid var(--border); font-size: 0.7rem;
}
.toast-container { position: fixed; bottom: 20px; right: 20px; z-index: 9999; }
.toast-msg {
  background: var(--surface); border: 1px solid var(--accent);
  color: var(--accent); padding: 12px 18px; border-radius: 8px;
  margin-top: 8px; box-shadow: 0 8px 24px rgba(0,0,0,0.4);
  animation: slidein 0.3s ease;
}
@keyframes slidein { from { transform: translateX(20px); opacity:0; } to { transform: translateX(0); opacity:1; } }
.form-range::-webkit-slider-thumb { background: var(--accent); }
.color-swatch { width: 24px; height: 24px; border-radius: 50%; display:inline-block; vertical-align: middle; border: 2px solid var(--border); }
footer { color: var(--muted); padding: 2rem 0; text-align: center; font-size: 0.85rem; }
.filter-tabs { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 1rem; }
.filter-tab {
  padding: 6px 14px; border-radius: 20px; cursor: pointer;
  background: var(--surface); border: 1px solid var(--border);
  color: var(--muted); font-size: 0.85rem; transition: all 0.2s ease;
}
.filter-tab.active, .filter-tab:hover { color: var(--accent); border-color: var(--accent); }
.modal-content { background: var(--surface); border: 1px solid var(--border); }
.formula-box {
  background: var(--surface-2); padding: 1rem; border-radius: 8px;
  border-left: 3px solid var(--accent); font-family: monospace; color: var(--accent);
}
small.delta { color: var(--muted); }
</style>
</head>
<body>

<nav class="navbar navbar-dark-custom px-4 py-2">
  <div class="container-fluid">
    <div class="d-flex align-items-center gap-3">
      <span class="brand">🌿 FractalFernery</span>
      <span class="nav-link-custom active" data-section="canvas"><i class="bi bi-palette"></i> Canvas</span>
      <span class="nav-link-custom" data-section="gallery"><i class="bi bi-grid-3x3-gap"></i> Gallery</span>
      <span class="nav-link-custom" data-section="about"><i class="bi bi-info-circle"></i> About</span>
    </div>
    <div class="d-flex align-items-center gap-3">
      <span id="currentName" class="text-muted small">Barnsley Fern</span>
      <button class="btn btn-accent btn-sm" id="exportBtn"><i class="bi bi-download"></i> Export PNG</button>
    </div>
  </div>
</nav>

<div class="container-fluid py-3">

  <!-- CANVAS SECTION -->
  <section class="section active" id="section-canvas">
    <div class="row g-3">
      <div class="col-lg-4">
        <div class="sidebar">
          <h6 class="text-uppercase text-muted small mb-2">Preset</h6>
          <select id="presetSelect" class="form-select form-select-sm mb-3"></select>

          <h6 class="text-uppercase text-muted small mb-2 d-flex justify-content-between">
            Transformations <span id="probWarning" class="badge bg-warning text-dark" style="display:none">probs &ne; 1</span>
          </h6>
          <div id="transformList"></div>
          <button class="btn btn-outline-success btn-sm w-100 mb-3" id="addTransform"><i class="bi bi-plus-lg"></i> Add Transform</button>

          <label class="form-label-sm">Iterations</label>
          <input type="number" class="form-control form-control-sm mb-3" id="iterationsInput" min="1000" max="500000" step="1000" value="50000">

          <div class="d-flex gap-2 mb-2">
            <button class="btn btn-accent btn-sm flex-grow-1" id="applyBtn"><i class="bi bi-play-fill"></i> Apply</button>
            <button class="btn btn-outline-warning btn-sm flex-grow-1" id="mutateBtn"><i class="bi bi-shuffle"></i> Mutate</button>
          </div>
          <button class="btn btn-outline-info btn-sm w-100" id="saveBtn"><i class="bi bi-bookmark-heart"></i> Save to Gallery</button>
        </div>
      </div>

      <div class="col-lg-8">
        <div class="canvas-wrap">
          <canvas id="fractalCanvas" width="800" height="800"></canvas>
          <div class="iter-badge" id="iterBadge">0 / 0 pts</div>
        </div>
        <div class="controls-row">
          <button class="btn btn-sm btn-accent" id="playBtn"><i class="bi bi-play-fill"></i> Play</button>
          <button class="btn btn-sm btn-outline-light" id="resetBtn"><i class="bi bi-arrow-counterclockwise"></i> Reset</button>
          <div class="d-flex align-items-center gap-2 ms-2">
            <small>Speed</small>
            <input type="range" class="form-range" id="speedSlider" min="1" max="100" value="40" style="width:140px">
          </div>
          <div class="d-flex align-items-center gap-2 ms-2">
            <small>Color</small>
            <input type="color" id="colorPicker" value="#4ade80" class="form-control form-control-color form-control-sm">
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- GALLERY SECTION -->
  <section class="section" id="section-gallery">
    <h3 class="mb-3"><i class="bi bi-grid-3x3-gap text-success"></i> Gallery</h3>
    <div class="filter-tabs" id="filterTabs">
      <span class="filter-tab active" data-cat="all">All</span>
      <span class="filter-tab" data-cat="fern">Fern</span>
      <span class="filter-tab" data-cat="tree">Tree</span>
      <span class="filter-tab" data-cat="spiral">Spiral</span>
      <span class="filter-tab" data-cat="snowflake">Snowflake</span>
      <span class="filter-tab" data-cat="custom">Custom</span>
    </div>
    <div class="row g-3" id="galleryGrid"></div>
  </section>

  <!-- ABOUT SECTION -->
  <section class="section" id="section-about">
    <div class="row justify-content-center">
      <div class="col-lg-8">
        <h2><i class="bi bi-info-circle text-success"></i> About FractalFernery</h2>
        <p class="text-muted">Iterated Function Systems (IFS) generate complex fractal geometry by repeatedly applying a small set of affine transformations to a point, chosen randomly per step (the "chaos game").</p>
        <h5 class="mt-4">Affine Transformation</h5>
        <div class="formula-box">
          x&prime; = a&middot;x + b&middot;y + e<br>
          y&prime; = c&middot;x + d&middot;y + f
        </div>
        <p class="text-muted mt-3">Each transform has its own probability of being selected. Surprisingly, almost any natural shape &mdash; ferns, trees, snowflakes, spirals &mdash; can be encoded in just a handful of 6-number matrices.</p>
        <h5 class="mt-4">References</h5>
        <ul class="text-muted">
          <li><a class="text-success" href="https://en.wikipedia.org/wiki/Iterated_function_system">Wikipedia: Iterated Function System</a></li>
          <li><a class="text-success" href="https://en.wikipedia.org/wiki/Barnsley_fern">Wikipedia: Barnsley Fern</a></li>
          <li><a class="text-success" href="https://en.wikipedia.org/wiki/Chaos_game">Wikipedia: Chaos Game</a></li>
        </ul>
      </div>
    </div>
  </section>
</div>

<!-- Save Modal -->
<div class="modal fade" id="saveModal" tabindex="-1">
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header">
        <h5 class="modal-title">Save Fractal</h5>
        <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
      </div>
      <div class="modal-body">
        <label class="form-label-sm">Name</label>
        <input class="form-control form-control-sm mb-2" id="saveName" value="My Fractal">
        <label class="form-label-sm">Category</label>
        <select class="form-select form-select-sm mb-2" id="saveCategory">
          <option value="custom">Custom</option>
          <option value="fern">Fern</option>
          <option value="tree">Tree</option>
          <option value="spiral">Spiral</option>
          <option value="snowflake">Snowflake</option>
        </select>
      </div>
      <div class="modal-footer">
        <button class="btn btn-secondary btn-sm" data-bs-dismiss="modal">Cancel</button>
        <button class="btn btn-accent btn-sm" id="confirmSaveBtn">Save</button>
      </div>
    </div>
  </div>
</div>

<div class="toast-container" id="toastContainer"></div>

<footer>FractalFernery &middot; made with 🌱 + linear algebra</footer>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
<script>
const canvas = document.getElementById('fractalCanvas');
const ctx = canvas.getContext('2d');
const iterBadge = document.getElementById('iterBadge');

let state = {
  presets: [],
  current: null,
  transformations: [],
  iterations: 50000,
  color: '#4ade80',
  points: [],
  bounds: null,
  drawnCount: 0,
  playing: false,
  animationId: null
};

function toast(msg) {
  const c = document.getElementById('toastContainer');
  const el = document.createElement('div');
  el.className = 'toast-msg';
  el.innerHTML = msg;
  c.appendChild(el);
  setTimeout(()=>el.remove(), 2800);
}

function api(url, opts={}) {
  return fetch(url, Object.assign({headers:{'Content-Type':'application/json'}}, opts)).then(r=>r.json());
}

async function loadPresets() {
  const data = await api('/api/presets');
  state.presets = data.presets;
  const sel = document.getElementById('presetSelect');
  sel.innerHTML = '';
  data.presets.forEach(p=>{
    const o = document.createElement('option');
    o.value = p.id; o.textContent = p.name;
    sel.appendChild(o);
  });
  loadPreset(data.presets[0].id);
}

function loadPreset(id) {
  const p = state.presets.find(x=>x.id===id);
  if (!p) return;
  state.current = p;
  state.transformations = JSON.parse(JSON.stringify(p.transformations));
  state.iterations = p.iterations;
  state.color = p.color;
  document.getElementById('iterationsInput').value = p.iterations;
  document.getElementById('colorPicker').value = p.color;
  document.getElementById('currentName').textContent = p.name;
  renderTransformList();
  apply();
}

function renderTransformList() {
  const wrap = document.getElementById('transformList');
  wrap.innerHTML = '';
  const fields = ['a','b','c','d','e','f'];
  let sumP = 0;
  state.transformations.forEach((t,i)=>{
    sumP += parseFloat(t.probability)||0;
    const card = document.createElement('div');
    card.className = 'transform-card';
    let html = `<div class="d-flex justify-content-between align-items-center mb-1">
      <strong class="small">T${i+1}</strong>
      <button class="btn btn-sm btn-outline-danger" data-del="${i}" style="padding:0 6px"><i class="bi bi-x"></i></button>
    </div><div class="matrix-grid">`;
    fields.forEach(f=>{
      html += `<input type="number" step="0.01" min="-2" max="2" class="form-control form-control-sm" data-i="${i}" data-f="${f}" value="${t[f]}" title="${f}">`;
    });
    html += `</div><div class="mt-2">
      <label class="form-label-sm d-flex justify-content-between">Probability <span>${(t.probability*100).toFixed(1)}%</span></label>
      <input type="range" min="0" max="1" step="0.01" class="form-range" data-i="${i}" data-f="probability" value="${t.probability}">
    </div>`;
    card.innerHTML = html;
    wrap.appendChild(card);
  });
  document.getElementById('probWarning').style.display = Math.abs(sumP-1) > 0.02 ? 'inline-block' : 'none';

  wrap.querySelectorAll('input').forEach(inp=>{
    inp.addEventListener('change', e=>{
      const i = parseInt(e.target.dataset.i);
      const f = e.target.dataset.f;
      state.transformations[i][f] = parseFloat(e.target.value);
      renderTransformList();
    });
  });
  wrap.querySelectorAll('[data-del]').forEach(b=>{
    b.addEventListener('click', e=>{
      const i = parseInt(b.dataset.del);
      state.transformations.splice(i,1);
      renderTransformList();
    });
  });
}

async function apply() {
  state.iterations = parseInt(document.getElementById('iterationsInput').value) || 50000;
  state.color = document.getElementById('colorPicker').value;
  const r = await api('/api/compute', {method:'POST', body: JSON.stringify({
    transformations: state.transformations, iterations: state.iterations
  })});
  state.points = r.points;
  state.bounds = r.bounds;
  state.drawnCount = 0;
  clearCanvas();
  drawAll();
}

function clearCanvas() {
  ctx.fillStyle = '#050a06';
  ctx.fillRect(0,0,canvas.width,canvas.height);
}

function projectPoint(x, y) {
  const b = state.bounds;
  const pad = 40;
  const w = canvas.width - pad*2, h = canvas.height - pad*2;
  const xr = b.xmax - b.xmin || 1;
  const yr = b.ymax - b.ymin || 1;
  const scale = Math.min(w/xr, h/yr);
  const cx = pad + (canvas.width - pad*2)/2;
  const cy = pad + (canvas.height - pad*2)/2;
  const px = cx + (x - (b.xmin + xr/2)) * scale;
  const py = cy - (y - (b.ymin + yr/2)) * scale;
  return [px, py];
}

function drawAll() {
  if (!state.points.length) return;
  ctx.fillStyle = state.color;
  for (let i=0; i<state.points.length; i++) {
    const [x,y] = state.points[i];
    const [px,py] = projectPoint(x,y);
    ctx.fillRect(px, py, 1, 1);
  }
  state.drawnCount = state.points.length;
  updateBadge();
}

function updateBadge() {
  iterBadge.textContent = `${state.drawnCount.toLocaleString()} / ${state.points.length.toLocaleString()} pts`;
}

function play() {
  if (state.playing) {
    state.playing = false;
    cancelAnimationFrame(state.animationId);
    document.getElementById('playBtn').innerHTML = '<i class="bi bi-play-fill"></i> Play';
    return;
  }
  if (state.drawnCount >= state.points.length) {
    state.drawnCount = 0;
    clearCanvas();
  }
  state.playing = true;
  document.getElementById('playBtn').innerHTML = '<i class="bi bi-pause-fill"></i> Pause';
  const step = () => {
    if (!state.playing) return;
    const speed = parseInt(document.getElementById('speedSlider').value);
    const pps = Math.round(10 + (speed/100)*4990);
    ctx.fillStyle = state.color;
    const end = Math.min(state.drawnCount + pps, state.points.length);
    for (let i=state.drawnCount; i<end; i++) {
      const [x,y] = state.points[i];
      const [px,py] = projectPoint(x,y);
      ctx.fillRect(px, py, 1, 1);
    }
    state.drawnCount = end;
    updateBadge();
    if (end < state.points.length) {
      state.animationId = requestAnimationFrame(step);
    } else {
      state.playing = false;
      document.getElementById('playBtn').innerHTML = '<i class="bi bi-play-fill"></i> Play';
    }
  };
  state.animationId = requestAnimationFrame(step);
}

// gallery
async function loadGallery(cat='all') {
  const url = cat==='all' ? '/api/gallery' : `/api/gallery?category=${cat}`;
  const data = await api(url);
  const grid = document.getElementById('galleryGrid');
  grid.innerHTML = '';
  // include presets in "all" or matching category
  const presets = state.presets.filter(p => cat==='all' || p.category===cat);
  presets.forEach(p => grid.appendChild(makeThumb(p, true)));
  data.fractals.forEach(f => grid.appendChild(makeThumb(f, false)));
  if (presets.length === 0 && data.fractals.length === 0) {
    grid.innerHTML = '<div class="col-12 text-center text-muted py-5">No fractals in this category yet.</div>';
  }
}

function makeThumb(fractal, isPreset) {
  const col = document.createElement('div');
  col.className = 'col-md-4 col-lg-3';
  col.innerHTML = `
    <div class="preset-thumb">
      <canvas width="200" height="200"></canvas>
      <div class="mt-2 d-flex justify-content-between align-items-center">
        <strong class="small">${fractal.name}</strong>
        <span class="color-swatch" style="background:${fractal.color}"></span>
      </div>
      <div class="d-flex justify-content-between align-items-center mt-1">
        <span class="badge badge-cat">${fractal.category}</span>
        <small class="text-muted">${isPreset?'preset':(fractal.created_at||'').slice(0,10)}</small>
      </div>
      <div class="mt-2 d-flex gap-1">
        <button class="btn btn-sm btn-accent flex-grow-1 load-btn"><i class="bi bi-box-arrow-in-down"></i> Load</button>
        ${isPreset?'':'<button class="btn btn-sm btn-outline-danger del-btn"><i class="bi bi-trash"></i></button>'}
      </div>
    </div>`;
  const c = col.querySelector('canvas');
  renderThumb(c, fractal);
  col.querySelector('.load-btn').addEventListener('click', ()=>{
    state.current = fractal;
    state.transformations = JSON.parse(JSON.stringify(fractal.transformations));
    state.iterations = fractal.iterations;
    state.color = fractal.color;
    document.getElementById('iterationsInput').value = fractal.iterations;
    document.getElementById('colorPicker').value = fractal.color;
    document.getElementById('currentName').textContent = fractal.name;
    renderTransformList();
    apply();
    showSection('canvas');
  });
  const delBtn = col.querySelector('.del-btn');
  if (delBtn) {
    delBtn.addEventListener('click', async ()=>{
      await fetch(`/api/gallery/${fractal.id}`, {method:'DELETE'});
      toast('Deleted \u2713');
      loadGallery(currentCat);
    });
  }
  return col;
}

function renderThumb(thumbCanvas, fractal) {
  const tctx = thumbCanvas.getContext('2d');
  tctx.fillStyle = '#050a06';
  tctx.fillRect(0,0,200,200);
  // compute small
  const tr = fractal.transformations;
  if (!tr.length) return;
  const total = tr.reduce((s,t)=>s+Math.max(0,t.probability),0)||1;
  const cum=[]; let acc=0;
  tr.forEach(t=>{acc+=Math.max(0,t.probability)/total; cum.push(acc);});
  let x=0,y=0;
  let pts=[];
  let xmin=Infinity,xmax=-Infinity,ymin=Infinity,ymax=-Infinity;
  const N=8000;
  for(let i=0;i<N;i++){
    const r=Math.random();
    let idx=0;
    for(let j=0;j<cum.length;j++){if(r<=cum[j]){idx=j;break;}}
    const t=tr[idx];
    const nx=t.a*x+t.b*y+t.e;
    const ny=t.c*x+t.d*y+t.f;
    x=nx;y=ny;
    if(i>20){pts.push([x,y]); if(x<xmin)xmin=x;if(x>xmax)xmax=x;if(y<ymin)ymin=y;if(y>ymax)ymax=y;}
  }
  const pad=10;
  const xr=xmax-xmin||1, yr=ymax-ymin||1;
  const scale=Math.min((200-pad*2)/xr,(200-pad*2)/yr);
  tctx.fillStyle = fractal.color;
  pts.forEach(([px,py])=>{
    const sx=100+(px-(xmin+xr/2))*scale;
    const sy=100-(py-(ymin+yr/2))*scale;
    tctx.fillRect(sx,sy,1,1);
  });
}

let currentCat = 'all';

// events
document.querySelectorAll('.nav-link-custom').forEach(n=>{
  n.addEventListener('click', ()=>showSection(n.dataset.section));
});
function showSection(name){
  document.querySelectorAll('.section').forEach(s=>s.classList.remove('active'));
  document.getElementById('section-'+name).classList.add('active');
  document.querySelectorAll('.nav-link-custom').forEach(n=>n.classList.toggle('active', n.dataset.section===name));
  if (name==='gallery') loadGallery(currentCat);
}

document.getElementById('presetSelect').addEventListener('change', e=>loadPreset(e.target.value));
document.getElementById('addTransform').addEventListener('click', ()=>{
  if (state.transformations.length >= 6) return toast('Max 6 transforms');
  state.transformations.push({a:0.5,b:0,c:0,d:0.5,e:0,f:0,probability:0.1});
  renderTransformList();
});
document.getElementById('applyBtn').addEventListener('click', apply);
document.getElementById('mutateBtn').addEventListener('click', async ()=>{
  const r = await api('/api/mutate', {method:'POST', body: JSON.stringify({
    transformations: state.transformations, mutation_strength: 0.08, mutation_rate: 0.3
  })});
  state.transformations = r.transformations;
  renderTransformList();
  toast(`Mutated: ${r.mutation_log.length} changes \uD83E\uDDEC`);
  apply();
});
document.getElementById('playBtn').addEventListener('click', play);
document.getElementById('resetBtn').addEventListener('click', ()=>{
  state.drawnCount = 0;
  clearCanvas();
  updateBadge();
  if (state.playing) play();
});
document.getElementById('colorPicker').addEventListener('input', e=>{
  state.color = e.target.value;
  clearCanvas();
  state.drawnCount = 0;
  drawAll();
});
document.getElementById('exportBtn').addEventListener('click', ()=>{
  const link = document.createElement('a');
  link.download = (state.current?.name || 'fractal').replace(/\s+/g,'_') + '.png';
  link.href = canvas.toDataURL('image/png');
  link.click();
});
document.getElementById('saveBtn').addEventListener('click', ()=>{
  document.getElementById('saveName').value = state.current?.name || 'My Fractal';
  new bootstrap.Modal(document.getElementById('saveModal')).show();
});
document.getElementById('confirmSaveBtn').addEventListener('click', async ()=>{
  const payload = {
    name: document.getElementById('saveName').value,
    category: document.getElementById('saveCategory').value,
    color: state.color,
    iterations: state.iterations,
    transformations: state.transformations
  };
  await api('/api/save', {method:'POST', body: JSON.stringify(payload)});
  bootstrap.Modal.getInstance(document.getElementById('saveModal')).hide();
  toast('Saved to Gallery \u2713');
});
document.getElementById('filterTabs').addEventListener('click', e=>{
  if (!e.target.classList.contains('filter-tab')) return;
  document.querySelectorAll('.filter-tab').forEach(t=>t.classList.remove('active'));
  e.target.classList.add('active');
  currentCat = e.target.dataset.cat;
  loadGallery(currentCat);
});

loadPresets();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)