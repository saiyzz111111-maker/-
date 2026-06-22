import importlib.util
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "render_case_report.py"


def load_module():
    spec = importlib.util.spec_from_file_location("render_case_report", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RenderCaseReportTests(unittest.TestCase):
    def test_renders_chinese_case_report_from_csv_files(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            case_dir = pathlib.Path(tmp)
            output = case_dir / "report.md"
            (case_dir / "competitors.csv").write_text(
                "marketplace,keyword,asin,url,brand,title,price_usd,rating,review_count,bsr_notes,fulfillment,seller_type,variation_count,material,core_claims,buyer_pain_points,review_themes,differentiation_notes,source_notes,collected_at\n"
                "US,bento lunch box,B000TEST,https://amazon.com/dp/B000TEST,Acme,Leakproof Bento Lunch Box,18.99,4.5,1200,#3 in Lunch Boxes,FBA,Brand,6,PP plastic,leakproof; microwave safe,lid hard to clean,seal leaks after months,better gasket and easier cleaning,Amazon page,2026-06-22\n",
                encoding="utf-8",
            )
            (case_dir / "product-opportunities.csv").write_text(
                "opportunity_id,keyword,target_customer,problem,demand_score,competition_score,margin_score,differentiation_score,risk_control_score,total_score_100,recommendation,reasoning\n"
                "opp-001,bento lunch box,office workers,leaks,4,3,5,4,3,,,\n",
                encoding="utf-8",
            )
            (case_dir / "scorecard.csv").write_text(
                "opportunity_id,keyword,target_customer,problem,demand_score,competition_score,margin_score,differentiation_score,risk_control_score,total_score_100,recommendation,reasoning\n"
                "opp-001,bento lunch box,office workers,leaks,4,3,5,4,3,79,test,需求稳定但需要差异化\n",
                encoding="utf-8",
            )
            (case_dir / "supply-costs.csv").write_text(
                "asin_or_opportunity_id,supplier_url,purchase_price_rmb,moq,weight_kg,package_notes,domestic_shipping_rmb,estimated_landed_cost_usd,target_price_usd,estimated_fba_fee_usd,referral_fee_rate,gross_margin_pct,notes\n"
                "opp-001,https://detail.1688.com/test,18,300,0.45,color box,1.2,5.80,18.99,4.20,0.15,0.42,样品待验证\n",
                encoding="utf-8",
            )

            module.render_report(case_dir, output)

            report = output.read_text(encoding="utf-8")
            self.assertIn("# Amazon US 选品案例报告", report)
            self.assertIn("bento lunch box", report)
            self.assertIn("B000TEST", report)
            self.assertIn("79", report)
            self.assertIn("test", report)
            self.assertIn("42%", report)


if __name__ == "__main__":
    unittest.main()
