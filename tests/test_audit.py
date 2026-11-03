import unittest
import pandas as pd
from scripts.audit_report import (AGE, BALANCE, SALARY_BAND, SALARY_HAPPINESS, ROOT,
                                  audit, metric, summarize)


class MetricTests(unittest.TestCase):
    def test_nulls_have_metric_specific_denominators(self):
        result = metric(pd.Series([0, 10, None]), 0, 10)
        self.assertEqual(result['valid_responses'], 2)
        self.assertEqual(result['mean'], 5)

    def test_out_of_scale_values_fail(self):
        with self.assertRaises(ValueError): metric(pd.Series([11]), 0, 10)

    def test_open_band_is_not_a_closed_midpoint(self):
        frame = pd.DataFrame({'Unique ID':['fictional-a','fictional-b'], AGE:[25,30],
                              SALARY_BAND:['0-40k','225k+'], 'Average Salery':[20,225],
                              SALARY_HAPPINESS:[4,None], BALANCE:[6,8]})
        result = summarize(frame)
        self.assertEqual(result['closed_band_midpoint_thousand_usd']['mean'],20)
        self.assertEqual(result['closed_band_midpoint_thousand_usd']['valid_responses'],1)
        self.assertNotIn('fictional-a',str(result))

    def test_reference_model_metrics_reconcile(self):
        result = audit(ROOT/'Global Data Workforce Insights.pbix')
        self.assertEqual(result['respondents'],630)
        self.assertEqual(result['salary_satisfaction_0_to_10']['valid_responses'],623)
        self.assertEqual(result['work_life_satisfaction_0_to_10']['valid_responses'],620)
        self.assertAlmostEqual(result['salary_satisfaction_0_to_10']['mean'],2660/623)
        self.assertAlmostEqual(result['work_life_satisfaction_0_to_10']['mean'],3560/620)
        self.assertEqual(result['visual_objects'],9)


if __name__ == '__main__': unittest.main()
