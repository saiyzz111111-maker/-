import csv
import importlib.util
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "score_handbag_opportunities.py"


def load_module():
    spec = importlib.util.spec_from_file_location("score_handbag_opportunities", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ScoreHandbagOpportunitiesTests(unittest.TestCase):
    def test_scores_handbag_opportunities_with_plan_weights(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            source = tmp_path / "handbag-opportunities.csv"
            output = tmp_path / "handbag-opportunity-scorecard.csv"
            source.write_text(
                "opportunity_id,category,keyword,demand_score,competition_score,profit_score,differentiation_score,risk_score,total_score_100,recommendation,reasoning\n"
                "bag-001,Crossbody Bags,small crossbody purse,4,3,5,4,3,,,\n"
                "bag-002,Wallets,wallets for women,2,2,2,2,2,,,\n",
                encoding="utf-8",
            )

            count = module.score_file(source, output)

            self.assertEqual(count, 2)
            with output.open(encoding="utf-8-sig", newline="") as output_file:
                rows = list(csv.DictReader(output_file))
            self.assertEqual(rows[0]["total_score_100"], "79")
            self.assertEqual(rows[0]["recommendation"], "test")
            self.assertEqual(rows[1]["total_score_100"], "40")
            self.assertEqual(rows[1]["recommendation"], "pass")

    def test_rejects_scores_outside_one_to_five(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            source = tmp_path / "handbag-opportunities.csv"
            output = tmp_path / "handbag-opportunity-scorecard.csv"
            source.write_text(
                "opportunity_id,category,keyword,demand_score,competition_score,profit_score,differentiation_score,risk_score,total_score_100,recommendation,reasoning\n"
                "bag-003,Totes,travel tote bag,4,3,6,4,3,,,\n",
                encoding="utf-8",
            )

            with self.assertRaises(ValueError):
                module.score_file(source, output)


if __name__ == "__main__":
    unittest.main()
