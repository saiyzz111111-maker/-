import importlib.util
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "render_sellersprite_handbag_report.py"


def load_module():
    spec = importlib.util.spec_from_file_location("render_sellersprite_handbag_report", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RenderSellerSpriteHandbagReportTests(unittest.TestCase):
    def test_renders_category_keyword_competitor_and_score_sections(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            case_dir = pathlib.Path(tmp)
            output = case_dir / "report.md"
            (case_dir / "category-market.csv").write_text(
                "marketplace,category,category_url,monthly_sales,monthly_revenue_usd,average_price_usd,product_concentration_pct,brand_concentration_pct,seller_concentration_pct,new_product_sales,new_product_sales_pct,china_seller_sales_pct,fba_sales_pct,units_sold_last_30_days,return_rate_pct,search_purchase_ratio_pct,average_listing_age_days,average_review_count,average_rating,a_plus_video_sales_pct,source_notes,collected_at\n"
                "US,Crossbody Bags,https://amazon.com/bestsellers/crossbody,604535,12673160,22.89,11.7,21.9,21.9,15767,2.61,76.06,93.99,5180,7.32,2.76,1140,6172,4.6,77.83,SellerSprite market analysis,2026-06-23\n",
                encoding="utf-8",
            )
            (case_dir / "keyword-market.csv").write_text(
                "marketplace,category,keyword,search_result_count,top20_monthly_sales,top20_monthly_revenue_usd,average_price_usd,top20_average_review_count,low_review_product_sales,new_product_sales,ad_density_pct,main_materials,main_colors,main_scenarios,source_notes,collected_at\n"
                "US,Crossbody Bags,small crossbody purse,2000,45000,980000,24.99,850,6200,1800,32,vegan leather,black; beige,travel; daily,SellerSprite keyword analysis,2026-06-23\n",
                encoding="utf-8",
            )
            (case_dir / "handbag-competitors.csv").write_text(
                "marketplace,category,keyword,asin,url,brand,title,price_usd,monthly_sales,monthly_revenue_usd,bsr_notes,rating,review_count,listing_age_days,variation_count,fulfillment,seller_country,material,size_capacity,core_claims,a_plus_video,thirty_day_sales_trend,buyer_pain_points,differentiation_notes,source_notes,collected_at\n"
                "US,Crossbody Bags,small crossbody purse,B000BAG,https://amazon.com/dp/B000BAG,SampleBrand,Small Crossbody Purse,24.99,1200,29988,#20 in Crossbody Bags,4.5,860,720,8,FBA,China,vegan leather,small phone wallet,lightweight; adjustable strap,yes,stable,zipper sticks; strap hardware fades,better zipper and metal hardware,SellerSprite ASIN insight,2026-06-23\n",
                encoding="utf-8",
            )
            (case_dir / "handbag-opportunity-scorecard.csv").write_text(
                "opportunity_id,category,keyword,demand_score,competition_score,profit_score,differentiation_score,risk_score,total_score_100,recommendation,reasoning\n"
                "bag-001,Crossbody Bags,small crossbody purse,4,3,5,4,3,79,test,容量稳定但需要五金和拉链差异化\n",
                encoding="utf-8",
            )

            module.render_report(case_dir, output)

            report = output.read_text(encoding="utf-8-sig")
            self.assertIn("# SellerSprite 北美包包市场调研报告", report)
            self.assertIn("Crossbody Bags", report)
            self.assertIn("small crossbody purse", report)
            self.assertIn("B000BAG", report)
            self.assertIn("79", report)
            self.assertIn("test", report)


if __name__ == "__main__":
    unittest.main()
