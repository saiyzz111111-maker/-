---
name: seller-sprite-handbag-research
description: "Structure Amazon US handbag market research with SellerSprite browser-plugin data. Use when Codex needs to guide or analyze SellerSprite-assisted research for handbags, purses, wallets, crossbody bags, totes, backpacks, clutches, shoulder bags, BSR category pages, keyword result pages, ASIN insight tables, market analysis dashboards, keyword mining, reverse ASIN, review analysis, or category opportunity scoring."
---

# SellerSprite Handbag Research

## Core Rule

Use SellerSprite as a decision-support tool, not as an absolute source of truth. Treat monthly sales, revenue, search volume, and keyword metrics as estimates. Preserve the source in `source_notes` and mark missing or uncertain data instead of inventing it.

The user logs in to SellerSprite and handles passwords, verification codes, purchases, and account settings. Read only the Amazon page and visible SellerSprite plugin data that the user has authorized for research.

Default marketplace is Amazon US. Write conclusions in Chinese, while preserving English category names, keywords, ASINs, listing terms, and product claims.

## Research Path

Start broad, then narrow:

1. Open Amazon Best Sellers > Handbags & Wallets.
2. Scan these subcategories with SellerSprite Market Analysis:
   `Clutches & Evening Bags`, `Crossbody Bags`, `Fashion Backpacks`, `Hobo Bags`, `Satchels`, `Shoulder Bags`, `Top-Handle Bags`, `Totes`, `Wallets`, `Wristlets`.
3. Fill `category-market.csv` with one row per subcategory.
4. Pick 2-3 subcategories worth deeper research.
5. For each selected subcategory, validate 3-5 keywords such as:
   `crossbody bags for women`, `tote bags for women`, `travel tote bag`, `small crossbody purse`, `wallets for women`, `evening clutch bag`, `clear stadium bag`, `vegan leather tote bag`.
6. Fill `keyword-market.csv`, then collect Top 20-50 competitor rows into `handbag-competitors.csv`.
7. Score opportunities in `handbag-opportunities.csv`.

## Required Tables

Use the templates under `shared/templates/`:

- `category-market.csv`: SellerSprite market overview for each handbag subcategory.
- `keyword-market.csv`: SellerSprite keyword/search-result validation.
- `handbag-competitors.csv`: Top ASIN competitor details from SellerSprite and Amazon.
- `handbag-opportunities.csv`: opportunity scores and recommendation.

When working in this repo, run:

```powershell
python .\scripts\score_handbag_opportunities.py --input <case>\handbag-opportunities.csv --output <case>\handbag-opportunity-scorecard.csv
python .\scripts\render_sellersprite_handbag_report.py --case <case> --output <case>\report.md
```

## Bag-Specific Pain Points

Classify buyer pain points into these buckets:

- zipper stuck, zipper broken, zipper feels cheap
- strap broke, shoulder strap uncomfortable, hardware fades
- capacity mismatch, phone does not fit, laptop/tablet does not fit
- cheap material, smell, peeling, color mismatch
- bag collapses, not structured, weak stitching
- too small, too large, heavy, return-rate risk

## Keyword Buckets

Group traffic and keyword mining output into:

- core category words
- scenario words
- material words
- audience words
- size and capacity words
- color words
- function words
- gift words

## Decision Rules

Score each opportunity from 1 to 5 in:

- demand: sales, revenue, search-purchase ratio, keyword breadth.
- competition: review threshold, concentration, brand strength, head-product moat.
- profit: price, weight/volume, 1688 cost, FBA fee, return risk.
- differentiation: material, structure, scenario, color, bundle, functional improvement.
- risk: infringement, seasonality, quality stability, return rate, compliance.

Use `proceed`, `test`, `watch`, or `pass`. Do not recommend `proceed` unless category demand, competitor gap, supply-cost assumptions, and quality-risk controls are all supported.
