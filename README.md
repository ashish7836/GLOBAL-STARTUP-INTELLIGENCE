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

**Coverage at a glance**

| | |
|---|---|
| Organisations | **1,001** |
| Countries | **55** |
| Sectors | **27** |
| Government agencies & public research institutes | **92** |
| Total payload | one **~260 KB** HTML file, no dependencies |

---

## Screenshots

### Sector atlas — 27 fields, one map
![Sector atlas](screenshots/02-atlas.jpg)

Every organisation is classified into exactly one sector, chosen by its primary technology. Each card carries the count and a share bar; clicking a sector filters the directory and jumps to it. Space (107), batteries (68) and AI (62) are the deepest columns in this edition.

### The directory — search and filter
![Directory with search, filters and cards](screenshots/03-directory.jpg)

Full-text search across name, country, region, sector, description and "why it matters" text. It combines with a sector select, a 55-country select, an organisation-type select, region chips and four sort orders. Cards are rendered 48 at a time with a **Show more** control, so a 1,001-entry dataset stays instant.

### Filtered — one sector, 30 fusion companies
![Filtered to fusion and artificial sun](screenshots/04-filtered.jpg)

Filters compose. This view is *Fusion & artificial sun*: private ventures (Commonwealth Fusion Systems, Helion, TAE, Zap, Proxima, Tokamak Energy) sitting alongside public programmes (ITER, NIF, EAST, KSTAR, JT-60SA, Wendelstein 7-X).

### Profile
![Company profile for Commonwealth Fusion Systems](screenshots/05-profile.jpg)

A focused panel with the description, the "why it matters" line, sector context, base country and type, a live count of peers in the same sector, and the official site. Close with ×, the backdrop, or Escape.

### Mobile
<img src="screenshots/06-mobile.jpg" alt="Mobile layout at 430px" width="330">

The atlas drops to two columns, the grid to one, and the header collapses to the brand and a single action.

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
| | | | Italy | 9 |

The remaining 35 countries — Algeria, Argentina, Austria, Belgium, Chile, Colombia, Czechia, Denmark, Egypt, Ghana, Hong Kong, Indonesia, Ireland, Kazakhstan, Kenya, Lithuania, Luxembourg, Malaysia, Mexico, New Zealand, Nigeria, Norway, Rwanda, Saudi Arabia, Senegal, Singapore, Slovakia, South Africa, Thailand, Tunisia, Turkey, Ukraine, United Arab Emirates, Uruguay, Vietnam — carry the rest.

### By organisation type

| Type | Entries |
|---|---|
| Startup | 411 |
| Public company | 378 |
| Private company | 120 |
| Government agency / SOE / regulator | 66 |
| Research institute / national lab | 26 |

---

## Features

- **1,001 curated entries**, each with a description and a distinct "why it matters" line — no filler rows.
- **27 sectors** from AI and accelerators to fusion, metallurgy and critical minerals.
- **Government and academia included as first-class entries**: ISRO, NASA, ESA, DARPA, ITER, NIF, EAST, KSTAR, IAEA, BARC, IGCAR, Fraunhofer, Max Planck, CNRS, CEA, CERN, AIST, RIKEN, A*STAR, ITRI, CSIRO, CSIR (India and South Africa), TÜBİTAK and more.
- **Honest status**: entries describe companies that failed or were acquired as such — Northvolt's bankruptcy and Lyten's asset purchase, Lilium's collapse, Volocopter's rescue by Wanfeng — instead of a stale "active" badge.
- **Instant filtering** across seven fields, five filter dimensions and four sorts.
- **Deliberately no invented numbers.** No funding totals, valuations or headcounts are asserted; funding changes monthly and is inconsistently disclosed. Verify at source.
- **Single file, zero dependencies** — no CDN, no fonts to fetch, no analytics, no cookies. Works from `file://` with no network.
- **Accessible**: labelled controls, `aria-live` result count, keyboard-openable cards, dialog semantics, Escape to close, `/` to focus search.
- **~260 KB total**, one request.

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
    ├── 01-hero.jpg
    ├── 02-atlas.jpg
    ├── 03-directory.jpg
    ├── 04-filtered.jpg
    ├── 05-profile.jpg
    └── 06-mobile.jpg
```

Inside `index.html`:

1. `<style>` — design tokens in `:root` (near-black canvas, hairline borders, mint/periwinkle accents), then layout, atlas, card, control and modal rules.
2. `<script id="dataset" type="application/json">` — the dataset, embedded as JSON.
3. `<script>` — `SECTORS` and `TYPES` maps, derived counts, the atlas renderer, `filtered()`, `render()`, `open()` and the event wiring.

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

Short keys keep the file small; the UI expands them. To add an entry, append one object to the JSON array — the atlas counts, hero metrics, country and sector dropdowns, region chips and all filters are derived at runtime, so nothing else needs editing.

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

The dataset was authored as Python tuples, validated and merged, then injected into the HTML template:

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
- **No invented figures.** Funding, valuation and headcount are not asserted. Where a company has failed, restructured or been acquired, the entry says so.
- **Dated.** Entries are research summaries as of **December 2026**. Corporate status changes quickly — a startup here may have been acquired or wound up since.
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

Plain HTML, CSS and vanilla JavaScript. No frameworks, no build step, no dependencies, no tracking. Type set in system serif and system sans; every colour, count and filter derived in the browser.

## License

Code and compiled content released for reference and research use. Company names, products and trademarks belong to their respective owners; this atlas is independent and not affiliated with any organisation listed.
