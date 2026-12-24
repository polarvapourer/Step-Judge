# @Author: Ibrahim Bashir
# @Date: 24 December 2026
# @Version: 1.0.0
# Checks that the simulator agrees with answers we can work out by hand.

import random
import unittest

from experiment import exact_rates, flag_rates, moved
from values import count_wins


class SimulatorTests(unittest.TestCase):
    # Once step 2 is known, every continuation gives the same result.
    def test_value_is_settled_after_step_2(self):
        rng = random.Random(1)
        self.assertEqual(count_wins([False, True], 50, rng), 50)
        self.assertEqual(count_wins([True, False], 50, rng), 0)

    # A move of exactly 0.2 must count.
    def test_move_of_exactly_one_fifth_counts(self):
        self.assertTrue(moved(5, 7, 10))
        self.assertFalse(moved(50, 69, 100))

    # The dice version must land close to the arithmetic version.
    def test_measured_rates_match_exact_rates(self):
        measured = flag_rates(20, 3000, seed=0)
        for got, expected in zip(measured, exact_rates(20)):
            self.assertAlmostEqual(got, expected, delta=0.03)


if __name__ == "__main__":
    unittest.main()
