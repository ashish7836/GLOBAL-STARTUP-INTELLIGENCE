# GLOBAL STARTUP INTELLIGENCE

**A deep-tech atlas: 1,001 companies, startups, government agencies and research institutes across 55 countries and 27 sectors — in one offline-capable HTML file.**

[**Open the live atlas →**](https://ashish7836.github.io/GLOBAL-STARTUP-INTELLIGENCE/)

![Global Startup Intelligence — hero](screenshots/01-hero.jpg)

---

## What this is

Most startup lists stop at software. This one starts at the physical world: lithography machines and wafer fabs, launch vehicles and satellite constellations, humanoid robots, gigafactories and solid-state cells, small modular reactors, tokamaks chasing the artificial sun, perovskite tandems, green steel, rare-earth separation, and the national labs and government agencies that fund the whole stack.

Every entry answers two questions in a few lines:

- **What it is** — the organisation and its technology, plainly stated.
- **Why it matters** — the specific capability, market position or technical choice that makes it worth knowing.

Plus its country, region, sector and type (startup, private company, public company, government, research institute), and a link to the official site so any claim can be checked at the source.

| | |
|---|---|
| Organisations | **1,001** |
| Countries | **55** |
| Sectors | **27** |
| Government agencies & public research institutes | **92** |
| Payload | one **~288 KB** HTML file, no dependencies |

---

## What makes it feel like a product, not a page

The whole atlas is one file, but it behaves like an application.

| Interaction | How it works |
|---|---|
| **Quick search** | `⌘K` / `Ctrl K` opens a command palette over all 1,001 entries — type, arrow to a hit, `↵` opens the profile. `Esc` closes. |
| **Shortlist** | Star any card (or row). Saves to `localStorage`, survives reloads, opens as a side drawer, and **Copy list** puts the names on your clipboard. |
| **Two views** | Grid or a dense **List** view for scanning; **Compact** toggles tighter cards when you want density. |
| **Deep links** | Every filter, sort and view is written to the URL hash — `#s=fusion&c=United+States` is a shareable slice of the atlas. |
| **Figures that filter** | Click a bar in *Sector depth* or *Country leaderboard*, or a row in the regional legend, and the directory jumps to that slice. |
| **Profile navigation** | `←` `→` step through the current filtered set inside the modal; **Copy link** shares the entry; peers in the same sector are one click away. |
| **Surprise me** | Opens a random entry from whatever you are currently looking at. |
| **Keyboard-first** | `/` focuses search, `Esc` closes any layer, cards are tabbable and open with `Enter`. |
| **Craft details** | Animated counters, scroll-linked progress line, cursor-tracked glow on cards, staggered reveal on scroll, and a full `prefers-reduced-motion` fallback. |

---

## Screenshots

### 1 · Hero
![Hero](screenshots/01-hero.jpg)

Editorial serif against a near-black canvas, aurora gradients that drift with the cursor, film grain, and a stats strip whose sub-labels are computed from the dataset (`411 startups · 378 listed · 120 private`).

### 2 · Figures — where the density is
![Figures](screenshots/02-figures.jpg)

Three charts built from the data at runtime: sector depth, a regional donut, and a country leaderboard. Every bar and legend row is a filter shortcut.

### 3 · Sector atlas
![Sector atlas](screenshots/03-atlas.jpg)

Twenty-seven sectors with live counts, share bars in the sector's own hue, and a hover peek at the first entries in each. Clicking a card filters the directory.

### 4 · Directory
![Directory](screenshots/04-directory.jpg)

Sticky faceted toolbar — search, sector, country, type, sort, compact — plus region chips with counts. Cards carry a sector tag, a country · region · type line, the description and the "why it matters" line.

### 5 · Filtered to fusion
![Fusion filter](screenshots/05-filtered.jpg)

One sector, 30 entries: private ventures beside public programmes. The count bar updates live and the URL hash records the slice.

### 6 · Profile
![Profile modal](screenshots/06-profile.jpg)

What it is, why it matters, sector definition, base and type, peers in the sector, official site, copy-link and arrow navigation.

### 7 · Shortlist
![Shortlist drawer](screenshots/07-shortlist.jpg)

A working reading list: star entries anywhere, reopen them later, copy the names out. Stored locally — no account, no server.

### 8 · Command palette
![Command palette](screenshots/08-palette.jpg)

`⌘K` from anywhere, fuzzy match on names, keyboard-driven.

### 9 · List view
![List view](screenshots/09-list.jpg)

A dense scannable table when you want to compare across sectors rather than read cards.

### 10 · Mobile
<img src="screenshots/10-mobile.jpg" alt="Mobile layout at 430px" width="330">

Single-column cards, two-column atlas, stacked controls, full-width drawer.

---

## Coverage

### By sector

| Sector | Entries |
|---|---|
| Space launch & satellites | 107 |
| Batteries & storage | 68 |
| Artificial intelligence | 62 |
| Electric vehicles & autonomy | 60 |
| Robotics & humanoids | 50 |
| Nuclear fission & SMRs | 45 |
| Climate, agri & food | 41 |
| Materials & metallurgy | 40 |
| AI chips & compute | 37 |
| Fintech & digital commerce | 37 |
| Chip equipment & materials | 36 |
| Quantum technology | 35 |
| Aerospace & aviation | 35 |
| Mining & critical minerals | 34 |
| National labs & agencies | 34 |
| Semiconductors & foundry | 30 |
| Fusion & artificial sun | 30 |
| Defence & dual-use | 29 |
| Biotech & health | 27 |
| Solar & renewables | 26 |
| Industrial automation & logistics | 24 |
| Wind, hydro & geothermal | 24 |
| Drones & autonomous flight | 20 |
| Charging & mobility | 19 |
| Hydrogen & clean fuels | 19 |
| Advanced manufacturing | 16 |
| Grid & power electronics | 16 |

### By region

| Region | Entries |
|---|---|
| North America | 311 |
| Asia | 308 |
| Europe | 275 |
| Africa | 28 |
| Oceania | 27 |
| Middle East | 26 |
| South America | 20 |
| Eurasia | 6 |

### By country (top 20)

| Country | Entries | | Country | Entries |
|---|---|---|---|---|
| United States | 281 | | Australia | 25 |
| China | 103 | | Netherlands | 20 |
| India | 89 | | Israel | 19 |
| Germany | 62 | | Switzerland | 17 |
| Japan | 55 | | Sweden | 15 |
| United Kingdom | 50 | | Taiwan | 13 |
| France | 49 | | Finland | 10 |
| South Korea | 33 | | Brazil | 9 |
| Canada | 30 | | Spain | 9 |
| Denmark | 9 | | Italy | 9 |

The remaining 34 countries — Algeria, Argentina, Austria, Belgium, Chile, Colombia, Czechia, Egypt, Ghana, Hong Kong, Indonesia, Ireland, Kazakhstan, Kenya, Lithuania, Luxembourg, Malaysia, Mexico, New Zealand, Nigeria, Norway, Rwanda, Saudi Arabia, Senegal, Singapore, Slovakia, South Africa, Thailand, Tunisia, Turkey, Ukraine, United Arab Emirates, Uruguay, Vietnam — carry the rest.

### By organisation type

| Type | Entries |
|---|---|
| Startup | 411 |
| Public company | 378 |
| Private company | 120 |
| Government agency / SOE / regulator | 66 |
| Research institute / national lab | 26 |

---

## Repository layout

```
GLOBAL-STARTUP-INTELLIGENCE/
├── index.html              # the whole application: markup, CSS, dataset, logic
├── README.md
├── data/                   # source of truth for the dataset
│   ├── chunk_a1.py … chunk_f.py   # authored entries, by theme
│   ├── merge.py            # validates, de-duplicates, writes companies.json
│   ├── companies.json      # 1,001 entries, short keys
│   ├── template.html       # the app with __DATA__ / __SECTORS__ placeholders
│   └── build.py            # injects the data and writes ../index.html
└── screenshots/
    ├── 01-hero.jpg  02-figures.jpg  03-atlas.jpg  04-directory.jpg
    ├── 05-filtered.jpg  06-profile.jpg  07-shortlist.jpg
    └── 08-palette.jpg  09-list.jpg  10-mobile.jpg
```

Inside `index.html`:

1. `<style>` — design tokens in `:root`, then atmosphere (sky gradients, grain, vignette), bar, hero, figures, atlas, toolbar, cards, rows, modal, palette, drawer and responsive rules.
2. `<script id="dataset" type="application/json">` — the dataset, embedded as JSON.
3. `<script>` — sector map and hues, derived counts, chart renderers, the atlas, `filtered()` / `render()`, `open()` with peer links, the command palette, the shortlist store, hash routing and the reveal/scroll observers.

### Data schema

Each of the 1,001 entries is one object with eight short keys:

```json
{"n":"Commonwealth Fusion Systems","c":"United States","r":"North America","s":"fusion",
 "t":"st","w":"MIT spin-out building SPARC and the ARC power plant using high-temperature superconducting magnets.",
 "e":"HTS magnet technology that shrinks tokamak size.","u":"https://cfs.energy"}
```

| Key | Meaning |
|---|---|
| `n` | Name |
| `c` | Country |
| `r` | Region |
| `s` | Sector key (`ai`, `fusion`, `battery`, …) |
| `t` | Type key (`st`, `pv`, `pub`, `gov`, `lab`) |
| `w` | What it is |
| `e` | Why it matters |
| `u` | Official website |

Short keys keep the file small; the UI expands them. Add one object to the array and the atlas counts, hero metrics, dropdowns, chips, charts and filters all pick it up — nothing else to edit.

---

## Run it locally

```bash
git clone https://github.com/ashish7836/GLOBAL-STARTUP-INTELLIGENCE.git
cd GLOBAL-STARTUP-INTELLIGENCE
open index.html            # macOS
# xdg-open index.html      # Linux
# start index.html         # Windows
```

Or serve it:

```bash
python3 -m http.server 8000
# http://localhost:8000
```

### Rebuilding from source data

```bash
cd data
python3 merge.py     # validates every row, de-duplicates, writes companies.json
python3 build.py     # injects JSON + sector map into template.html -> ../index.html
```

`merge.py` asserts that every row has eight fields, that sector and type keys are valid, that URLs start with `http`, and that no two organisations share a name — so a typo fails the build instead of shipping a broken card.

---

## Deployment

Published with **GitHub Pages** from the `main` branch root:

1. **Settings → Pages**
2. Source: *Deploy from a branch*
3. Branch: `main`, folder `/ (root)`

Because the app is `index.html` at the root, a push to `main` republishes the site. No workflow or build action is involved.

**Live URL:** https://ashish7836.github.io/GLOBAL-STARTUP-INTELLIGENCE/

---

## Methodology and caveats

- **Scope.** Organisations with an identifiable technology programme: venture-backed startups, listed companies, state-owned enterprises, government agencies and public research institutes. Coverage is concentrated in the 55 countries that host most deep-tech activity, with a foothold on every inhabited continent.
- **It is a map, not a census.** There are hundreds of thousands of deep-tech companies. This edition selects those that define a field or hold a notable technical position. Absence means "not selected", never "does not exist".
- **One sector per organisation**, assigned by primary technology. A battery recycler sits under batteries; a lithography maker under equipment rather than foundry; a conglomerate is filed where its most distinctive capability lies.
- **No invented figures.** Funding, valuation and headcount are not asserted. Where a company has failed, restructured or been acquired, the entry says so — Northvolt's bankruptcy and Lyten's asset purchase, Lilium's collapse, Volocopter's rescue by Wanfeng.
- **Dated.** Entries are research summaries as of **December 2026**. Corporate status changes quickly.
- **Links.** Each entry points to the organisation's primary public domain. After rebrands, mergers or shutdowns some will redirect or go dark.
- **Not advice.** Nothing in this repository is investment, legal or engineering advice. Verify material facts against primary sources before relying on them.

## Sources for verification

- [WIPO · Global Innovation Index](https://www.wipo.int/global_innovation_index/en/2025/)
- [StartupBlink · Ecosystem Index](https://www.startupblink.com/)
- [Crunchbase · Company and funding data](https://www.crunchbase.com/)
- [Tracxn · Startup intelligence](https://tracxn.com/)
- [US SEC · EDGAR filings](https://www.sec.gov/edgar/search/)
- [IAEA · Nuclear status and safeguards](https://www.iaea.org/)
- [ITER · Fusion programme](https://www.iter.org/)
- [SIA · Semiconductor industry data](https://www.semiconductors.org/)
- [IEA · Energy technology tracking](https://www.iea.org/)
- [Space-Track · Orbital catalogues](https://www.space-track.org/)

---

## Built with

Plain HTML, CSS and vanilla JavaScript. No frameworks, no build step at runtime, no dependencies, no tracking. Every count, chart, hue and filter is derived in the browser from the embedded dataset.

## License

Code and compiled content released for reference and research use. Company names, products and trademarks belong to their respective owners; this atlas is independent and not affiliated with any organisation listed.
