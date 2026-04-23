# BH Google Ads Audit Dashboard

Interactive dashboard to visualise Google Ads spend, keywords, and search terms
categorised by intent: **Buyers, Sellers, Landlords, Off Plan, Tenants, Career, Generic**.

## Features

- **Overview** — KPI cards, spend/clicks donut charts, category bubble chart
- **Categories** — Treemap (keyword spend drilldown), bar chart, per-category cards
- **Venn / Overlap** — Chord diagram showing spend flow between overlapping categories, multi-category keyword table
- **Campaigns** — Spend bar, campaign × category heatmap, campaigns table
- **Keywords** — Full sortable/filterable table with category pills
- **Search Terms** — Same as keywords, for actual search queries
- Date range picker and campaign multi-select filter
- CSV upload (export from Google Ads UI and drag-and-drop)
- Live Google Ads API mode (when `google-ads.yaml` is configured)

## Quick Start (Demo Mode)

```bash
pip install flask
python app.py
```

Open http://localhost:5000 — runs with realistic demo data, no API keys needed.

## Connect to Live Google Ads Data

1. `pip install -r requirements.txt`
2. Copy the template: `cp google-ads.yaml.template google-ads.yaml`
3. Fill in your credentials (see template comments for how to get them)
4. Restart the app — the sidebar badge will show **Live Data**

## CSV Upload (no API needed)

Export a **Keywords** or **Search Terms** report from Google Ads UI, then click
**⬆ Upload CSV** in the sidebar. Required columns:
`Keyword` (or `Search term`), `Campaign`, `Ad group`, `Match type`,
`Impressions`, `Clicks`, `Cost`, `Conversions`.

## Keyword Categories

| Category | Intent |
|---|---|
| Buyers | Purchasing / investing in property |
| Sellers | Selling / listing / valuations |
| Landlords | Renting out / property management |
| Off Plan | New developments / payment plans |
| Tenants | Finding a rental |
| Career | Jobs / recruitment |
| Generic / Brand | Brand terms, generic location searches |

Keywords matching multiple categories appear in the **Venn / Overlap** section.
