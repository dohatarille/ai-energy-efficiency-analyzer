
from energy_calculator import calculate_energy, compare_workloads
import csv


def get_positive_number(prompt):
    """Get a valid positive number from the user."""

    while True:
        try:
            value = float(input(prompt))

            if value < 0:
                print("Please enter a number greater than or equal to zero.")
            else:
                return value

        except ValueError:
            print("Invalid input. Please enter a number.")


def collect_workload(name):
    """Collect information about one computing workload."""

    print(f"\nEnter information for {name}:")

    power = get_positive_number("Average power consumption (watts): ")
    runtime = get_positive_number("Runtime per execution (seconds): ")
    runs = get_positive_number("Number of executions: ")

    if not runs.is_integer():
        print("Number of executions must be a whole number.")
        return collect_workload(name)

    return calculate_energy(power, runtime, int(runs))

def load_sample_workloads():
    """Load illustrative computing workloads from a CSV file."""

    workloads = []

    with open("sample_workloads.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            workload = calculate_energy(
                float(row["power_watts"]),
                float(row["runtime_seconds"]),
                int(row["number_of_runs"])
            )

            workloads.append({
                "name": row["workload"],
                "results": workload
            })

    return workloads
def main():
    print("=" * 50)
    print("       AI ENERGY EFFICIENCY ANALYZER")
    print("=" * 50)

    print("\nThis tool estimates energy consumption")
    print("and compares two computing workloads.")
    print("\nNote: Results are estimates, not direct measurements.")

    workload_a = collect_workload("Workload A")
    workload_b = collect_workload("Workload B")

    comparison = compare_workloads(workload_a, workload_b)

    print("\n" + "=" * 50)
    print("                 RESULTS")
    print("=" * 50)

    for name, workload in [
        ("Workload A", workload_a),
        ("Workload B", workload_b)
    ]:
        print(f"\n{name}")
        print(f"Energy per execution: {workload['energy_per_run_wh']:.6f} Wh")
        print(f"Total energy: {workload['total_energy_wh']:.6f} Wh")
        print(f"Total energy: {workload['total_energy_kwh']:.8f} kWh")

    print("\n" + "-" * 50)
    print("COMPARISON")
    print("-" * 50)

   print(f"More energy-efficient: {comparison['more_energy_efficient']}")
print(f"Energy difference: {comparison['energy_difference_wh']:.6f} Wh")
print(f"Percentage difference: {comparison['energy_savings_percent']:.2f}%")
    print("\n" + "=" * 50)
    print("SAMPLE WORKLOAD DATASET")
    print("=" * 50)

    sample_workloads = load_sample_workloads()

    for workload in sample_workloads:
        results = workload["results"]

        print(f"\n{workload['name']}")
        print(f"Total energy: {results['total_energy_wh']:.4f} Wh")
        print(f"Total energy: {results['total_energy_kwh']:.6f} kWh")

    print("\nNote: Sample values are illustrative, not measured.")
print("\nAnalysis complete!")


if __name__ == "__main__":
    main()
