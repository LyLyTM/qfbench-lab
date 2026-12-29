import unittest
from fractions import Fraction

from qfbench_lab import core as c


class TestGap(unittest.TestCase):
    def test_gap(self):
        self.assertEqual(c.gap_points(), Fraction(191, 10))

    def test_ratio(self):
        self.assertEqual(c.pass_ratio(), Fraction(617, 426))

    def test_odds_ratio(self):
        self.assertEqual(c.odds_ratio(), Fraction(617 * 574, 383 * 426))

    def test_headroom(self):
        self.assertEqual(c.headroom_closure(), Fraction(191, 574))

    def test_failure_ratio(self):
        self.assertEqual(c.failure_ratio(), Fraction(574, 383))


class TestCensus(unittest.TestCase):
    def test_assertions_per_task(self):
        self.assertEqual(c.assertions_per_task_lower_bound(), Fraction(1650, 43))
        self.assertGreater(float(c.assertions_per_task_lower_bound()), 38.37)

    def test_configs(self):
        self.assertEqual(c.total_configs(), 47)

    def test_runs(self):
        self.assertEqual(c.config_task_runs(), 4042)
        self.assertEqual(c.assertion_checks_lower_bound(), 155100)

    def test_tasks_per_domain(self):
        self.assertEqual(c.tasks_per_domain(), Fraction(43, 4))


class TestDenominators(unittest.TestCase):
    def test_not_k_over_86(self):
        self.assertEqual(c.rounding_candidates(86, 617), [])
        self.assertEqual(c.rounding_candidates(86, 426), [])

    def test_not_k_over_87(self):
        self.assertEqual(c.rounding_candidates(87, 617), [])
        self.assertEqual(c.rounding_candidates(87, 426), [])

    def test_smallest_common_denominator(self):
        first = c.common_denominators(200)[0]
        self.assertEqual(first, (47, [29], [20]))

    def test_repeats_need_ten(self):
        reps = c.repeat_denominators(12)
        self.assertEqual(reps[0], (10, 860, [531], [366]))

    def test_nearest_counts(self):
        self.assertEqual(c.nearest_count(c.BEST_PASS_PCT), 53)
        self.assertEqual(c.nearest_count(c.BASELINE_PASS_PCT), 37)


class TestCompounding(unittest.TestCase):
    def test_implied_per_assertion(self):
        self.assertAlmostEqual(c.implied_per_assertion_pass(0.617), 0.9875, places=3)
        self.assertAlmostEqual(c.implied_per_assertion_pass(0.426), 0.9780, places=3)

    def test_round_trip(self):
        p = c.implied_per_assertion_pass(0.617)
        self.assertAlmostEqual(c.task_pass_from_assertion(p), 0.617, places=9)

    def test_table(self):
        self.assertAlmostEqual(c.task_pass_from_assertion(0.99), 0.680, places=2)
        self.assertAlmostEqual(c.task_pass_from_assertion(0.98), 0.461, places=2)
        self.assertAlmostEqual(c.task_pass_from_assertion(0.95), 0.140, places=2)

    def test_doubling_squares(self):
        self.assertAlmostEqual(c.doubled_assertions_pass(0.617), 0.3807, places=3)
        self.assertAlmostEqual(c.doubled_assertions_pass(0.426), 0.1815, places=3)


class TestUncertainty(unittest.TestCase):
    def test_wilson_nearest(self):
        lo, hi = c.wilson(53)
        self.assertAlmostEqual(lo, 0.5106, places=3)
        self.assertAlmostEqual(hi, 0.7120, places=3)
        lo, hi = c.wilson(37)
        self.assertAlmostEqual(lo, 0.3308, places=3)
        self.assertAlmostEqual(hi, 0.5356, places=3)

    def test_se(self):
        self.assertAlmostEqual(c.rate_se(0.617), 0.0524, places=3)
        self.assertAlmostEqual(c.rate_se(0.426), 0.0533, places=3)

    def test_mcnemar_range(self):
        lo, hi = c.mcnemar_p_range(53, 37)
        self.assertAlmostEqual(lo, 2 / 2 ** 16, places=9)
        self.assertAlmostEqual(hi, 0.0970, places=3)

    def test_sample_size(self):
        self.assertAlmostEqual(c.sample_size_per_group(), 103.45, places=1)
        self.assertGreater(c.sample_size_per_group(), c.TASKS)


class TestSelection(unittest.TestCase):
    def test_expected_max_z(self):
        self.assertAlmostEqual(c.expected_max_z(9), 1.494, places=2)
        self.assertAlmostEqual(c.expected_max_z(47), 2.219, places=2)

    def test_uplift(self):
        self.assertAlmostEqual(c.selection_uplift_points(47), 11.96, places=1)
        self.assertAlmostEqual(c.selection_uplift_points(9), 8.05, places=1)


if __name__ == "__main__":
    unittest.main()
