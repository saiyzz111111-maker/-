#!/usr/bin/env python3
"""Render a Markdown report from an Amazon US research case folder."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as csv_file:
        return list(csv.DictReader(csv_file))


def pct(value: str) -> str:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return value or ""
    if number <= 1:
        number *= 100
    return f"{number:.0f}%"


def table(headers: list[str], rows: list[list[str]]) -> str:
    if not rows:
        return "_暂无数据_"
    header_line = "| " + " | ".join(headers) + " |"
    divider = "| " + " | ".join(["---"] * len(headers)) + " |"
    body = ["| " + " | ".join(cell.replace("\n", " ").strip() for cell in row) + " |" for row in rows]
    return "\n".join([header_line, divider, *body])


def render_report(case_dir: str | Path, output_path: str | Path) -> None:
    case_dir = Path(case_dir)
    output_path = Path(output_path)
    competitors = read_csv(case_dir / "competitors.csv")
    scorecard_path = case_dir / "scorecard.csv"
    opportunities = read_csv(scorecard_path if scorecard_path.exists() else case_dir / "product-opportunities.csv")
    supply_costs = read_csv(case_dir / "supply-costs.csv")

    keyword = ""
    if opportunities:
        keyword = opportunities[0].get("keyword", "")
    elif competitors:
        keyword = competitors[0].get("keyword", "")

    lines = [
        "# Amazon US 选品案例报告",
        "",
        f"- 关键词: {keyword or '未填写'}",
        f"- 生成日期: {dt.date.today().isoformat()}",
        f"- 竞品数量: {len(competitors)}",
        f"- 机会数量: {len(opportunities)}",
        "",
        "## 选品评分",
    ]

    opportunity_rows = [
        [
            row.get("opportunity_id", ""),
            row.get("keyword", ""),
            row.get("total_score_100", ""),
            row.get("recommendation", ""),
            row.get("reasoning", ""),
        ]
        for row in opportunities
    ]
    lines.append(table(["ID", "Keyword", "Score", "Recommendation", "Reasoning"], opportunity_rows))

    lines.extend(["", "## 竞品概览"])
    competitor_rows = [
        [
            row.get("asin", ""),
            row.get("brand", ""),
            row.get("price_usd", ""),
            row.get("rating", ""),
            row.get("review_count", ""),
            row.get("core_claims", ""),
            row.get("buyer_pain_points", ""),
        ]
        for row in competitors
    ]
    lines.append(table(["ASIN", "Brand", "Price", "Rating", "Reviews", "Claims", "Pain Points"], competitor_rows))

    lines.extend(["", "## 供应链与利润"])
    supply_rows = [
        [
            row.get("asin_or_opportunity_id", ""),
            row.get("purchase_price_rmb", ""),
            row.get("estimated_landed_cost_usd", ""),
            row.get("target_price_usd", ""),
            row.get("estimated_fba_fee_usd", ""),
            pct(row.get("gross_margin_pct", "")),
            row.get("notes", ""),
        ]
        for row in supply_costs
    ]
    lines.append(table(["ID", "Purchase RMB", "Landed USD", "Target USD", "FBA Fee", "Gross Margin", "Notes"], supply_rows))

    lines.extend(
        [
            "",
            "## 人工复核清单",
            "- 核对 Amazon 页面价格、评分、评论数是否为最新。",
            "- 补齐缺失的 BSR、FBA 费用、包装重量和供应商报价。",
            "- 检查认证、专利、儿童用品、电池、食品接触等风险。",
            "- 用小批量样品验证质量一致性和差异化卖点。",
        ]
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render an Amazon NA case report.")
    parser.add_argument("--case", required=True, help="Case folder containing competitors/supply/opportunities CSV files")
    parser.add_argument("--output", required=True, help="Markdown report output path")
    args = parser.parse_args()
    render_report(args.case, args.output)
    print(f"Rendered report -> {args.output}")


if __name__ == "__main__":
    main()
