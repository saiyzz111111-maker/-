---
name: amazon-na-product-selection
description: "Score and decide Amazon US product opportunities for North America selection using competitor CSV data, public Amazon observations, manual research notes, and 1688 or domestic supply-cost assumptions. Use when Codex needs to compare niches, calculate a 100-point opportunity score, combine Amazon competitor evidence with supply costs, or recommend pass, watch, test, or proceed without paid APIs."
---

# Amazon NA Product Selection

## Core Rule

Use evidence from public Amazon research, user-provided CSV files, screenshots, and supply-cost assumptions. Do not rely on paid APIs unless the user provides exported files.

Default marketplace is Amazon US. Write the decision in Chinese, keep English keywords, Amazon claims, ASINs, and listing terms unchanged.

## Required Inputs

Use as much as available:

- `competitors.csv`: competitor facts, price, rating, reviews, claims, pain points, and differentiation notes.
- `supply-costs.csv`: 1688 or supplier cost, MOQ, weight, estimated landed cost, target price, estimated FBA fee, referral fee, gross margin.
- `product-opportunities.csv`: opportunity row with 1-5 scores for demand, competition, margin, differentiation, and risk control.

If no CSV exists, build the same fields in the answer and ask the user to confirm missing cost assumptions before making a strong proceed recommendation.

## Scoring

Score each dimension from 1 to 5. Higher is better.

- `demand_score`: visible buyer demand, review volume, search result density, repeat-use need.
- `competition_score`: lower direct competition, weaker listings, fewer entrenched brands.
- `margin_score`: estimated gross margin, shipping/FBA burden, price ceiling.
- `differentiation_score`: credible product, bundle, material, packaging, or positioning gap.
- `risk_control_score`: lower compliance, return, seasonality, patent, breakage, and review-risk exposure.

Use this formula:

```text
total_score_100 = 20 * (0.25*demand + 0.20*competition + 0.25*margin + 0.20*differentiation + 0.10*risk_control)
```

Recommendation defaults:

- `proceed`: 85-100, strong evidence and margin.
- `test`: 70-84, worth small-batch validation.
- `watch`: 55-69, collect more evidence or wait.
- `pass`: below 55, weak or risky.

## Workflow

1. Check data sufficiency: competitor evidence, cost assumptions, risk signals.
2. Fill or update `product-opportunities.csv`.
3. If working in this repo, run `scripts/score_opportunities.py` to calculate totals.
4. Compare top competitors against supply-cost reality.
5. Produce a decision report:
   - recommendation: pass/watch/test/proceed
   - score and score reasoning
   - must-validate assumptions
   - concrete next research tasks

## Output Format

```markdown
## 选品结论
- Recommendation:
- Total score:
- 一句话判断:

## 评分理由
- demand:
- competition:
- margin:
- differentiation:
- risk control:

## 下一步
- ...
```

Never present a high-confidence recommendation when price, review volume, or supply cost is missing. Mark it as `watch` or `data incomplete` until the missing evidence is supplied.
