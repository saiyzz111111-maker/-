#!/usr/bin/env python3
"""Render a Markdown report for SellerSprite-assisted handbag research."""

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


def cell(value: str | None) -> str:
    return (value or "").replace("\n", " ").strip()


def table(headers: list[str], rows: list[list[str]]) -> str:
    if not rows:
        return "_暂无数据_"
    header_line = "| " + " | ".join(headers) + " |"
    divider = "| " + " | ".join(["---"] * len(headers)) + " |"
    body = ["| " + " | ".join(cell(value) for value in row) + " |" for row in rows]
    return "\n".join([header_line, divider, *body])


def render_report(case_dir: str | Path, output_path: str | Path) -> None:
    case_dir = Path(case_dir)
    output_path = Path(output_path)
    categories = read_csv(case_dir / "category-market.csv")
    keywords = read_csv(case_dir / "keyword-market.csv")
    competitors = read_csv(case_dir / "handbag-competitors.csv")
    scorecard_path = case_dir / "handbag-opportunity-scorecard.csv"
    opportunities = read_csv(scorecard_path if scorecard_path.exists() else case_dir / "handbag-opportunities.csv")

    lines = [
        "# SellerSprite 北美包包市场调研报告",
        "",
        f"- 生成日期: {dt.date.today().isoformat()}",
        "- 默认站点: Amazon US",
        f"- 类目数量: {len(categories)}",
        f"- 关键词数量: {len(keywords)}",
        f"- 竞品数量: {len(competitors)}",
        f"- 机会数量: {len(opportunities)}",
        "",
        "## 类目大盘",
    ]

    lines.append(
        table(
            ["Category", "Monthly Sales", "Revenue", "Avg Price", "Concentration", "China Seller", "FBA", "Reviews", "Rating"],
            [
                [
                    row.get("category", ""),
                    row.get("monthly_sales", ""),
                    row.get("monthly_revenue_usd", ""),
                    row.get("average_price_usd", ""),
                    row.get("product_concentration_pct", ""),
                    row.get("china_seller_sales_pct", ""),
                    row.get("fba_sales_pct", ""),
                    row.get("average_review_count", ""),
                    row.get("average_rating", ""),
                ]
                for row in categories
            ],
        )
    )

    lines.extend(["", "## 关键词验证"])
    lines.append(
        table(
            ["Category", "Keyword", "Top20 Sales", "Top20 Revenue", "Avg Price", "Avg Reviews", "Materials", "Scenarios"],
            [
                [
                    row.get("category", ""),
                    row.get("keyword", ""),
                    row.get("top20_monthly_sales", ""),
                    row.get("top20_monthly_revenue_usd", ""),
                    row.get("average_price_usd", ""),
                    row.get("top20_average_review_count", ""),
                    row.get("main_materials", ""),
                    row.get("main_scenarios", ""),
                ]
                for row in keywords
            ],
        )
    )

    lines.extend(["", "## 竞品拆解"])
    lines.append(
        table(
            ["ASIN", "Brand", "Price", "Sales", "Rating", "Reviews", "Claims", "Pain Points"],
            [
                [
                    row.get("asin", ""),
                    row.get("brand", ""),
                    row.get("price_usd", ""),
                    row.get("monthly_sales", ""),
                    row.get("rating", ""),
                    row.get("review_count", ""),
                    row.get("core_claims", ""),
                    row.get("buyer_pain_points", ""),
                ]
                for row in competitors
            ],
        )
    )

    lines.extend(["", "## 机会评分"])
    lines.append(
        table(
            ["ID", "Category", "Keyword", "Score", "Recommendation", "Reasoning"],
            [
                [
                    row.get("opportunity_id", ""),
                    row.get("category", ""),
                    row.get("keyword", ""),
                    row.get("total_score_100", ""),
                    row.get("recommendation", ""),
                    row.get("reasoning", ""),
                ]
                for row in opportunities
            ],
        )
    )

    lines.extend(
        [
            "",
            "## 包包类目复核清单",
            "- 核对卖家精灵销量、销售额和关键词数据的更新时间。",
            "- 对候选类目补 1688 成本、重量、包装尺寸和 FBA 费用。",
            "- 检查拉链、肩带、五金、容量、材质、异味、包型和退货风险。",
            "- 对 Top 20 竞品至少抽查 1-3 星评论，确认痛点不是单一偶发问题。",
            "- 进入样品阶段前检查外观专利、品牌词和图片侵权风险。",
        ]
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render SellerSprite handbag market research report.")
    parser.add_argument("--case", required=True, help="Case folder containing SellerSprite handbag CSV files")
    parser.add_argument("--output", required=True, help="Markdown report output path")
    args = parser.parse_args()
    render_report(args.case, args.output)
    print(f"Rendered SellerSprite handbag report -> {args.output}")


if __name__ == "__main__":
    main()
