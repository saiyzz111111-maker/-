import csv
import importlib.util
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "score_opportunities.py"


def load_module():
    spec = importlib.util.spec_from_file_location("score_opportunities", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ScoreOpportunitiesTests(unittest.TestCase):
    def test_scores_rows_with_weighted_formula_and_recommendation(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            source = tmp_path / "product-opportunities.csv"
            output = tmp_path / "scorecard.csv"
            source.write_text(
                "opportunity_id,keyword,target_customer,problem,demand_score,competition_score,margin_score,differentiation_score,risk_control_score,total_score_100,recommendation,reasoning\n"
                "opp-001,bento lunch box,office workers,leaks,4,3,5,4,3,,,\n"
                "opp-002,heated socks,outdoor workers,cold feet,2,2,2,2,2,,,\n",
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
            source = tmp_path / "product-opportunities.csv"
            output = tmp_path / "scorecard.csv"
            source.write_text(
                "opportunity_id,keyword,target_customer,problem,demand_score,competition_score,margin_score,differentiation_score,risk_control_score,total_score_100,recommendation,reasoning\n"
                "opp-003,test niche,test customer,test problem,6,3,3,3,3,,,\n",
                encoding="utf-8",
            )

            with self.assertRaises(ValueError):
                module.score_file(source, output)


if __name__ == "__main__":
    unittest.main()
