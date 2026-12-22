import unittest

from energy_calculator import calculate_energy, compare_workloads


class TestEnergyCalculator(unittest.TestCase):

    def test_energy_calculation(self):
        result = calculate_energy(100, 60, 2)

        self.assertAlmostEqual(result["energy_per_run_wh"], 1.6666667, places=5)
        self.assertAlmostEqual(result["total_energy_wh"], 3.3333333, places=5)
        self.assertAlmostEqual(result["total_energy_kwh"], 0.0033333, places=5)

    def test_zero_power(self):
        result = calculate_energy(0, 60, 2)
        self.assertEqual(result["total_energy_wh"], 0)

    def test_zero_runtime(self):
        result = calculate_energy(100, 0, 2)
        self.assertEqual(result["total_energy_wh"], 0)

    def test_negative_power_rejected(self):
        with self.assertRaises(ValueError):
            calculate_energy(-10, 60, 1)

    def test_negative_runtime_rejected(self):
        with self.assertRaises(ValueError):
            calculate_energy(100, -60, 1)

    def test_negative_runs_rejected(self):
        with self.assertRaises(ValueError):
            calculate_energy(100, 60, -1)

    def test_workload_comparison(self):
        workload_a = calculate_energy(100, 60, 1)
        workload_b = calculate_energy(200, 60, 1)

        result = compare_workloads(workload_a, workload_b)

        self.assertEqual(result["more_energy_efficient"], "Workload A")

    def test_energy_savings_percentage(self):
        workload_a = calculate_energy(100, 60, 1)
        workload_b = calculate_energy(200, 60, 1)

        result = compare_workloads(workload_a, workload_b)

        self.assertAlmostEqual(result["energy_savings_percent"], 50.0)
        self.assertAlmostEqual(result["energy_difference_wh"], 1.6666667, places=5)

    def test_equal_energy_workloads(self):
        workload_a = calculate_energy(100, 60, 1)
        workload_b = calculate_energy(100, 60, 1)

        result = compare_workloads(workload_a, workload_b)

        self.assertEqual(
            result["more_energy_efficient"],
            "Both workloads consume equal energy."
        )
        self.assertEqual(result["energy_savings_percent"], 0.0)

