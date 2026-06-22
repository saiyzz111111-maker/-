---
name: amazon-na-competitor-analysis
description: "Analyze Amazon US competitors, ASINs, product pages, search results, screenshots, buyer pain points, reviews, listing angles, and competitor CSV tables for North America product research. Use when Codex needs to collect or structure public Amazon competitor data, summarize review themes, identify differentiation opportunities, or prepare competitor rows for CSV-based Amazon US research without paid APIs."
---

# Amazon NA Competitor Analysis

## Core Rule

Use public, user-provided, or browser-visible information only. Do not depend on paid APIs such as Sorftime, SIF, Helium10, JungleScout, or Keepa unless the user explicitly provides exported data.

Default marketplace is Amazon US. Keep analysis in Chinese, but preserve English Amazon terms, keywords, product titles, claims, and field names when they are useful for listing work.

## Input Priority

Prefer these inputs in order:

1. Product keyword plus ASIN list, for example: `bento lunch box: B000..., B001...`
2. Amazon product URLs or search result URLs.
3. Screenshots, copied listing text, review snippets, or an existing `competitors.csv`.

If key fields are missing, continue with available data and list `data gaps` instead of inventing facts.

## Workflow

1. Define the research target: marketplace, keyword, customer scenario, and product boundary.
2. Inspect each ASIN or URL when browser access or pasted content is available.
3. Extract competitor facts into the `competitors.csv` schema:
   `marketplace, keyword, asin, url, brand, title, price_usd, rating, review_count, bsr_notes, fulfillment, seller_type, variation_count, material, core_claims, buyer_pain_points, review_themes, differentiation_notes, source_notes, collected_at`.
4. Classify review and listing signals:
   - `core_claims`: headline promises, feature claims, materials, size, bundle, compatibility.
   - `buyer_pain_points`: repeated complaints, friction, quality issues, missing features.
   - `review_themes`: positive and negative buyer language, not generic assumptions.
   - `differentiation_notes`: realistic product, bundle, packaging, content, or positioning angles.
5. Summarize competitor landscape in Chinese:
   - 价格带 and value ladder.
   - 主流卖点 and common sameness.
   - 差评痛点 and product improvement openings.
   - Listing/visual opportunities.
   - Data gaps and next collection tasks.

## Output Format

When the user wants structured data, output CSV-ready rows first, then a short analysis.

When the user asks for judgment, use this shape:

```markdown
## 竞品结论
- 市场/关键词:
- 主要价格带:
- 竞争强度:
- 可差异化方向:
- 主要风险:

## CSV Rows
...

## Data Gaps
- ...
```

## Handoff To Selection

After competitor analysis, suggest using `$amazon-na-product-selection` only when there is enough information to score demand, competition, margin, differentiation, and risk control. Do not score margin without supply-cost assumptions or 1688 cost data.
