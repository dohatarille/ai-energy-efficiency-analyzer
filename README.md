# AI Energy Efficiency Analyzer

A Python-based tool for estimating and comparing the energy consumption of computing workloads.

## Project Overview

Computing workloads consume energy, and understanding that consumption is an important step toward improving computational efficiency.

This project provides a simple tool to estimate energy usage based on power consumption, runtime, and number of executions. It also compares two workloads to identify differences in estimated energy consumption.

## Features

- Calculates energy consumption in watt-hours (Wh).
- Converts energy consumption into kilowatt-hours (kWh).
- Compares two computing workloads.
- Calculates the energy difference and percentage difference.
- Includes input validation.
- Uses automated unit tests.
- Runs tests automatically through GitHub Actions.

## Energy Calculation

The tool uses the following formula:

Energy (Wh) = Power (W) × Runtime (seconds) / 3600

Total energy is calculated by multiplying the energy per execution by the number of executions.

## Technologies

- Python
- Git and GitHub
- GitHub Actions
- Python unittest

## Running the Project

Clone the repository:

    git clone https://github.com/dohatarille/ai-energy-efficiency-analyzer.git

Navigate into the project folder:

    cd ai-energy-efficiency-analyzer

Run the program:

    python main.py

Run automated tests:

    python -m unittest -v

## Limitations

This tool produces estimates using user-provided average power consumption and runtime values. It does not directly measure hardware energy usage or benchmark actual AI models.

Results depend on the accuracy of the input values.

## Future Improvements

- Add real-world computing workload measurements.
- Compare additional workloads.
- Explore ways to reduce computational energy consumption.
- Expand analysis and reporting capabilities.
