# 🌿 FractalFernery

> *Where linear algebra meets the living world — grow, mutate, and export stunning botanical fractals in your browser.*

---

## 📖 Description

FractalFernery is an interactive web application that generates procedural botanical fractals using **Iterated Function Systems (IFS)** — including ferns, trees, spirals, and snowflakes — rendered live on an HTML canvas. Tweak transformation matrices with real-time parameter sliders, watch your fractal grow step-by-step, and export your creations as PNG images. It's a beautiful intersection of linear algebra, chaos theory, and nature's hidden geometry.

---

## ✨ Features

- 🌱 **Multiple Fractal Presets** — Barnsley Fern, Cyclosorus Fern, trees, spirals, snowflakes, and more
- 🎛️ **Real-Time Parameter Sliders** — Mutate IFS transformation matrices on the fly and see instant results
- 🎬 **Step-by-Step Animation** — Watch your fractal grow point-by-point with animated iteration playback
- 🎲 **Randomised Mutations** — Procedurally mutate transformation coefficients to discover entirely new forms
- 🖼️ **PNG Export** — Save your fractal creations as high-quality PNG images with one click
- 🎨 **Custom Colour Themes** — Each preset ships with a signature colour; fully customisable
- 🔢 **IFS Engine** — Affine transforms with configurable probabilities faithfully reproduce natural fractal geometry
- ⚡ **Lightweight Backend** — Flask API serves presets and computes IFS data; all rendering happens client-side on canvas

---

## 🚀 Installation & Running

**Prerequisites:** Python 3.8+ and `pip`

```bash
# 1. Clone the repository
git clone https://github.com/sami-23/FractalFernery.git
cd FractalFernery

# 2. (Recommended) Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the development server
python server.py
```

Then open your browser and navigate to:

```
http://localhost:5000
```

You should see:

```
Server started OK on :5000
```

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Backend** | [Flask](https://flask.palletsprojects.com/) | Web server & REST API for preset/fractal data |
| **Math Engine** | Python `math` | Affine transform calculations for IFS |
| **Randomisation** | Python `random` | Probabilistic transform selection & mutation |
| **Data Format** | `json` | Serialising fractal presets and IFS parameters |
| **Frontend** | HTML5 Canvas + JavaScript | Real-time fractal rendering in the browser |
| **Styling** | CSS | UI layout, sliders, and controls |

---

## 📸 Screenshot

![Screenshot](screenshot.png)

---

## 🙌 Credits

Built by **Sami Malik** using **Claude** (Anthropic) + **GPT-4o** (OpenAI) via [Project Factory](https://github.com/sami-23)