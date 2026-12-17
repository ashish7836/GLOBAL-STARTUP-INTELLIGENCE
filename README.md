# GLOBAL STARTUP INTELLIGENCE

**A single-file, offline-capable directory of notable startups and innovation companies across the world — searchable by country, sector and business status.**

[**Open the live directory →**](https://ashish7836.github.io/GLOBAL-STARTUP-INTELLIGENCE/)

![Global Startup Intelligence — hero](screenshots/01-hero.jpg)

---

## What this is

GLOBAL STARTUP INTELLIGENCE is a curated research dashboard. It presents **41 company profiles** spanning **18 countries** across **6 continental groupings**, from early-stage venture-backed companies to listed incumbents.

Each profile answers five questions:

| Field | What it tells you |
|---|---|
| **What it is** | The company in one line |
| **What it is doing** | Current products and operations |
| **Mission / goals** | The stated mission, kept separate from inference |
| **Funding context** | Qualitative funding notes — deliberately not a live valuation figure |
| **Future direction** | Broad strategic direction, not a prediction |

Every profile links to the company's official website so any material claim can be checked at the source.

The whole thing is **one HTML file**: no build step, no framework, no backend, no tracking. Search and filters run entirely in your browser, and the page works from a local file with no internet connection.

---

## Screenshots

### Directory and filters
![Directory with search and filters](screenshots/02-directory.jpg)

Full-text search across name, country, sector, description, mission and stage — combined with country, industry and status dropdowns, region tabs, and A–Z / country / industry sorting. The result counter always shows how many of the 41 profiles match.

### Filtered view — Asia + keyword search
![Filtered to Asia with a keyword search](screenshots/03-filtered.jpg)

Region tab plus a keyword match, narrowed from 41 profiles to 9. Filters compose: pick a region, then a country, then type a keyword.

### Company profile
![Company profile modal for Sarvam AI](screenshots/04-profile-modal.jpg)

Clicking **Explore profile ↗** opens a detail view with the five research fields, the official site link, and a verification reminder. Close with the × button, a click on the backdrop, or the Escape key.

### Responsive layout
<img src="screenshots/05-mobile.jpg" alt="Mobile layout at 430px width" width="330">

The grid collapses to a single column on phones; region tabs scroll horizontally and the control row stacks.

---

## Features

- **41 curated profiles** across fintech, AI, e-commerce, mobility, space, semiconductors, robotics, climate, design software and media.
- **194 country options** in the country selector (the hero panel rounds this to "195 country filter options"), with profiles concentrated in the 18 ecosystems covered by this edition.
- **6 regional tabs** — Asia, Europe, North America, South America, Africa, Oceania. Two Eurasian profiles carry a `Europe / Eurasia` label and surface under both Europe and Asia, so no profile is hidden by the region filter.
- **Full-text search** over seven fields per company, with instant filtering and a live match count.
- **Composable filters** — region tab + country + industry + status + keyword, with a one-click **Reset**.
- **Three sort orders** — A–Z, by country, by industry.
- **Accessible modal** — `role="dialog"`, `aria-modal`, labelled by the profile title, Escape to close.
- **Zero dependencies** — no CDN, no fonts to fetch, no analytics. Renders the same offline.
- **~44 KB total**, single request.

---

## Coverage at a glance

| Region | Profiles |
|---|---|
| Asia | 19 |
| North America | 8 |
| Europe | 5 |
| Africa | 3 |
| Europe / Eurasia | 2 |
| South America | 2 |
| Oceania | 2 |
| **Total** | **41** |

| Country | Profiles |
|---|---|
| India | 6 |
| China | 5 |
| United States | 5 |
| Japan | 3 |
| South Korea | 3 |
| Sweden | 3 |
| Canada, Russia, Australia, Nigeria | 2 each |
| France, United Kingdom, Brazil, Colombia, Mexico, Kenya, Indonesia, Singapore | 1 each |

**Companies included:** Airwallex, Anthropic, Ather Energy, ByteDance, Canva, Cohere, Coupang, Databricks, DeepSeek, DJI, Flutterwave, Gojek / GoTo, Grab, Jumia, Kavak, Klarna, M-KOPA, Mercari, Meesho, Mistral AI, Northvolt, Nubank, OpenAI, Ozon, Pony.ai, Preferred Networks, Rappi, Razorpay, Rebellions, Revolut, Sakana AI, Sarvam AI, Skyroot Aerospace, Spotify, Stripe, Toss (Viva Republica), Unitree Robotics, Waabi, Waymo, Yandex, Zepto.

---

## Repository layout

```
GLOBAL-STARTUP-INTELLIGENCE/
├── index.html                 # the entire application (markup, CSS, data, JS)
├── README.md                  # this file
└── screenshots/
    ├── 01-hero.jpg
    ├── 02-directory.jpg
    ├── 03-filtered.jpg
    ├── 04-profile-modal.jpg
    └── 05-mobile.jpg
```

Inside `index.html`:

- `<style>` — a single design-token block (`:root` variables) plus layout, card, tab, control and modal styles.
- `const companies = [...]` — the dataset, one object per company with `name`, `country`, `region`, `industry`, `stage`, `status`, `what`, `doing`, `mission`, `funding`, `future`, `site`.
- Rendering functions — `filtered()`, `render()` and `openProfile()`, which build the grid and the modal from the dataset.

---

## Run it locally

No tooling needed — open the file:

```bash
git clone https://github.com/ashish7836/GLOBAL-STARTUP-INTELLIGENCE.git
cd GLOBAL-STARTUP-INTELLIGENCE
open index.html          # macOS
# xdg-open index.html    # Linux
# start index.html       # Windows
```

Or serve it if you prefer a real HTTP origin:

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

---

## Add or edit a company

Append one object to the `companies` array in `index.html`, keeping the same keys:

```js
{
  "name": "Example Co",
  "country": "India",
  "region": "Asia",
  "industry": "Fintech",
  "stage": "Growth-stage private",
  "status": "Active · private",
  "what": "One-line description.",
  "doing": "What the company currently ships or operates.",
  "mission": "The stated mission, attributed as stated.",
  "funding": "Qualitative funding note; avoid asserting an unverified total.",
  "future": "Broad strategic direction, flagged as direction not prediction.",
  "site": "https://example.com"
}
```

The country, industry and status dropdowns, the region tabs' counts and the hero metric all update from the array — no other file to touch. `region` should be one of `Asia`, `Europe`, `Europe / Eurasia`, `North America`, `South America`, `Africa`, `Oceania`.

---

## Deployment

The site is published with **GitHub Pages** from the `main` branch root:

1. Repository **Settings → Pages**.
2. **Source:** *Deploy from a branch*.
3. **Branch:** `main`, folder `/ (root)`.

Because the app is `index.html` at the root, no build action or workflow is required — a push to `main` republishes the site.

**Live URL:** https://ashish7836.github.io/GLOBAL-STARTUP-INTELLIGENCE/

---

## Methodology and data notes

These are the rules the directory itself states, repeated here so they travel with the code:

- **Coverage.** This is a curated starter directory, not a census. The country selector lists 194 countries, but profiles exist for 18 of them. A country with no cards means this edition has not added a profile — not that the country has no startups.
- **Funding.** Funding descriptions are intentionally qualitative where current totals are not consistently disclosed. Historic fundraising is not cash on hand, valuation or current financial health. Public companies are labelled separately from private ones.
- **Status.** Status labels are high-level research notes, not legal or investment verification. Corporate structures, listings, acquisitions, insolvency proceedings and operating footprints change; for example, a profile carries a bankruptcy/restructuring note rather than a clean "active" label where that history exists.
- **Future direction.** The profiles separate stated mission from broad strategic direction. Directional notes are not promises, predictions or investment advice.
- **Verification.** Every profile links to the official site. Confirm material facts — funding rounds, valuation, ownership, operating status — against company announcements, filings and regulator records.

Nothing here is investment, legal or financial advice.

## Research sources used for ecosystem context

- [WIPO · Global Innovation Index 2026](https://www.wipo.int/web-publications-preview/global-innovation-index-2026/en/special-theme-2026-powering-entrepreneurs-at-the-frontier-of-science-turning-pilots-into-pipelines.html)
- [StartupBlink · Ecosystem Index](https://www.startupblink.com/)
- [Hurun · Global Unicorn Index](https://www.hurun.net/en-US/Info/Detail?num=H8T2K8V7Z6J9)
- [Tracxn · Startup and funding intelligence](https://tracxn.com/)
- [Crunchbase · Company and funding data](https://www.crunchbase.com/)
- [US SEC · EDGAR company filings](https://www.sec.gov/edgar/search/)

---

## Built with

Plain HTML, CSS and vanilla JavaScript. No frameworks, no dependencies, no build step, no cookies, no analytics.

## License

Content and code released for reference and research use. Company names and trademarks belong to their respective owners; the directory is independent and not affiliated with any company listed.
