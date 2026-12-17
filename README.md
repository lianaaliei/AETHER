# 🪐 AETHER

**Planet Lab: design a world, test its physics.**

Pick a star, set a planet's mass, orbit and atmosphere, and AETHER works out its temperature, gravity, year length, whether it can hold liquid water and which gases it keeps. Then compare your world with real exoplanets from the NASA Exoplanet Archive. It runs in your browser with no sign-up, no API keys and no install.

[Screens](#-screens) · [Physics](#-the-physics) · [Run it](#-run-it-locally) · [Deploy](#-deploy-for-free) · [Structure](#-project-structure)

---

## 📱 Screens

### 🔬 Lab
- **Presets:** Earth, Mars, Venus, or randomize
- **Star:** spectral type (M, K, Sun, F, A), temperature and radius
- **Orbit:** distance in AU
- **Planet:** mass, radius (automatic or manual override), surface pressure, albedo and greenhouse level, from none to Venus-like
- **Live results:** surface and equilibrium temperature, star luminosity, insolation, gravity, escape velocity, density, year length and the habitable zone
- **Visuals:** an orbit diagram with the habitable zone and a rendered planet whose surface look follows its conditions
- **Liquid water** check and **atmosphere retention** for H₂, H₂O, N₂ and CO₂
- **My worlds:** name and save your designs on this device

### 🌍 Real Worlds
- Confirmed exoplanets with mass, radius and orbit data
- Search by planet or star, and filter by Rocky, Sub-Neptune, Giant or in the habitable zone
- Detail view with a Wikipedia summary, plus one tap to open any planet in the Lab or add it to Compare

### ⚖️ Compare
Put up to three worlds, real or your own, side by side with Earth. Insolation bars use a log scale.

### 📐 Science
Every formula the app uses, explained, along with the limits of the model.

---

## 🧮 The physics

| Quantity | Formula |
|---|---|
| Star luminosity | `L = R² · (T / 5778)⁴` L☉ |
| Habitable zone | `√(L/1.1) … √(L/0.53)` AU |
| Equilibrium temperature | `Teq = 278.6 · (1−A)^¼ · L^¼ / √d` |
| Surface temperature (grey greenhouse) | `Ts ≈ Teq · (1 + 0.75τ)^¼` |
| Insolation | `S = L / d²` |
| Radius from mass | `M^0.27` (below 2 M⊕), `M^0.55` (up to 130 M⊕), then 11.5 R⊕ |
| Surface gravity | `g = M / R²` |
| Escape velocity | `v = 11.19 √(M/R)` km/s |
| Density | `ρ = 5.51 M / R³` g/cm³ |
| Orbital period | `P = √(d³ / L^0.25)` yr |
| Boiling point | Clausius–Clapeyron |
| Gas retention | `v_esc > 6 · √(3kT/m)` |

Liquid water needs a pressure above the triple point (0.006 bar) and a temperature between freezing and boiling.

> ⚠️ This is a simple energy-balance model. It ignores clouds, tidal locking, heat transport, stellar flares and chemistry, and it does not determine habitability.

---

## 📡 Live data

- On load, AETHER queries the **NASA Exoplanet Archive** for the 300 most recently discovered planets with full data, plus the current count of confirmed planets
- It refreshes when you return to the tab and every 6 hours
- A built-in snapshot of well-known exoplanets keeps the app working offline; the badge shows whether you are seeing live data or the snapshot

---

## ✨ Features

- **Single file:** the whole app lives in `index.html`
- **Private:** no accounts, no tracking, no cookies. Saved worlds stay in local storage.
- **Responsive**, for phones, tablets and desktops

---

## 🚀 Run it locally

No build step and no dependencies. Double-click `index.html`, or serve the folder:

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

---

## 🌐 Deploy for free

The app is fully static, so any static host works.

**GitHub Pages**
1. Create a public repository and upload all files in this folder.
2. Go to **Settings → Pages**, choose *Deploy from a branch*, branch `main`, folder `/ (root)`.
3. The site goes live at `https://<username>.github.io/<repo-name>/`.

**Netlify or Cloudflare Pages:** drag and drop the folder, no settings needed.

---

## 🗂 Project structure

```
index.html         the whole app: layout, styles, script and offline snapshot
aether-hero.jpg    hero image
```

**Tech stack:** HTML, CSS and vanilla JavaScript · SVG. No frameworks and no external libraries.

---

## 📚 Data sources

- [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu): planetary system composite parameters
- [Wikipedia](https://www.wikipedia.org): planet summaries and images (CC BY-SA)
