def calculate_energy(power_watts, runtime_seconds, number_of_runs=1):
    """
    Estimate energy consumption for a computing workload.

    Args:
        power_watts: Average power consumption in watts.
        runtime_seconds: Runtime for one execution in seconds.
        number_of_runs: Number of times the workload executes.

    Returns:
        Dictionary containing estimated energy consumption.
    """

    if power_watts < 0:
        raise ValueError("Power cannot be negative.")

    if runtime_seconds < 0:
        raise ValueError("Runtime cannot be negative.")

    if number_of_runs < 0:
        raise ValueError("Number of runs cannot be negative.")

    energy_per_run_wh = (power_watts * runtime_seconds) / 3600

    total_energy_wh = energy_per_run_wh * number_of_runs

    return {
        "energy_per_run_wh": energy_per_run_wh,
        "total_energy_wh": total_energy_wh,
        "total_energy_kwh": total_energy_wh / 1000
    }


def compare_workloads(workload_a, workload_b):
    """
    Compare the estimated energy consumption of two workloads.
    """

    energy_a = workload_a["total_energy_wh"]
    energy_b = workload_b["total_energy_wh"]

    if energy_a < energy_b:
        more_efficient = "Workload A"
    elif energy_b < energy_a:
        more_efficient = "Workload B"
    else:
        more_efficient = "Both workloads consume equal energy."

    energy_difference = abs(energy_a - energy_b)

    higher_energy = max(energy_a, energy_b)

    if higher_energy == 0:
        savings_percent = 0.0
    else:
        savings_percent = (
            energy_difference / higher_energy
        ) * 100

    return {
        "more_energy_efficient": more_efficient,
        "energy_difference_wh": energy_difference,
        "energy_savings_percent": savings_percent
    }
