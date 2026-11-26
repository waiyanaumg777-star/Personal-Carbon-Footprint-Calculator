"""Tests for calculations, recommendations, and the console menu."""

import subprocess
import sys
import unittest
from pathlib import Path

from carbon_footprint import Footprint, MonthlyActivity, calculate_footprint, recommend_action


class CalculationTests(unittest.TestCase):
    def test_reference_calculation(self):
        result = calculate_footprint(MonthlyActivity("Peninsular Malaysia", 0.740, 300, 3, 40, 10))
        self.assertAlmostEqual(result.electricity, 74.0)
        self.assertAlmostEqual(result.petrol, 93.91, places=2)
        self.assertAlmostEqual(result.diesel, 26.89, places=2)
        self.assertAlmostEqual(result.total, 194.80, places=2)

    def test_each_region(self):
        for region, factor, expected in [
            ("Peninsular Malaysia", 0.740, 74.0),
            ("Sabah", 0.539, 53.9),
            ("Sarawak", 0.199, 19.9),
        ]:
            with self.subTest(region=region):
                self.assertAlmostEqual(
                    calculate_footprint(MonthlyActivity(region, factor, 100, 1, 0, 0)).total,
                    expected,
                )

    def test_recommendation_branches(self):
        for result, expected in [
            (Footprint(0, 0, 0), "No emissions"),
            (Footprint(20, 1, 2), "Electricity contributes most"),
            (Footprint(1, 10, 2), "Road fuel contributes most"),
            (Footprint(10, 8, 2), "Both categories contribute equally"),
        ]:
            with self.subTest(result=result):
                self.assertIn(expected, recommend_action(result))


class ConsoleTests(unittest.TestCase):
    def run_console(self, inputs):
        process = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("carbon_footprint.py"))],
            input=inputs, capture_output=True, text=True, timeout=5, check=True,
        )
        self.assertEqual(process.stderr, "")
        return process.stdout

    def test_normal_menu_and_latest_estimate(self):
        output = self.run_console("2\n1\n1\n300\n3\n40\n10\n2\n3\n4\n")
        self.assertIn("No estimate yet", output)
        self.assertEqual(output.count("194.80"), 2)
        self.assertIn("Road fuel contributes most", output)
        self.assertIn("Sabah: 0.539", output)
        self.assertIn("Thank you", output)

    def test_invalid_inputs_and_zero_recovery(self):
        output = self.run_console("9\n1\n9\n2\n\nabc\n-1\nnan\ninf\n1000001\n0\n0\n2.5\n1001\n1\n0\n0\n4\n")
        self.assertIn("Invalid option", output)
        self.assertIn("Choose 1, 2, or 3", output)
        self.assertEqual(output.count("Enter a number"), 2)
        self.assertEqual(output.count("Enter a finite amount"), 4)
        self.assertEqual(output.count("Enter a whole number"), 3)
        self.assertIn("No emissions were estimated", output)

    def test_new_calculation_replaces_previous_one(self):
        output = self.run_console("1\n1\n300\n3\n40\n10\n1\n3\n100\n1\n0\n0\n2\n4\n")
        self.assertEqual(output.count("194.80"), 1)
        self.assertEqual(output.count("Sarawak ---"), 2)
        self.assertEqual(output.count("19.90"), 4)
        self.assertIn("Electricity contributes most", output)

    def test_end_of_input_closes_cleanly(self):
        output = self.run_console("1\n1\n")
        self.assertIn("Input ended. Closing the calculator.", output)
        self.assertIn("Thank you", output)


if __name__ == "__main__":
    unittest.main()
