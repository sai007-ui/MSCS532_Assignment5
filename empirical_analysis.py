"""
Assignment 5: Empirical Analysis of Quicksort

This program compares the execution times of
Deterministic Quicksort and Randomized Quicksort
using different input sizes and data distributions.
"""

import random
import time
import pandas as pd
import sys

# Increase recursion limit for larger test cases
sys.setrecursionlimit(10000)

from quicksort import quicksort
from randomized_quicksort import randomized_quicksort


def generate_data(size, data_type):
    """
    Generate test data based on the specified distribution.

    Parameters:
        size (int): Number of elements
        data_type (str): random, sorted, or reverse

    Returns:
        list: Generated array
    """

    if data_type == "random":
        return [random.randint(1, 100000) for _ in range(size)]

    elif data_type == "sorted":
        return list(range(size))

    elif data_type == "reverse":
        return list(range(size, 0, -1))

    else:
        raise ValueError("Invalid data type")


def benchmark(size, data_type):
    """
    Measure execution times for deterministic and randomized Quicksort.

    Parameters:
        size (int): Input size
        data_type (str): Input distribution

    Returns:
        tuple: (deterministic_time, randomized_time)
    """

    # Generate identical input for both algorithms
    original_array = generate_data(size, data_type)

    deterministic_array = original_array.copy()
    randomized_array = original_array.copy()

    # Measure deterministic Quicksort
    start_time = time.perf_counter()

    quicksort(
        deterministic_array,
        0,
        len(deterministic_array) - 1
    )

    deterministic_time = time.perf_counter() - start_time

    # Measure randomized Quicksort
    start_time = time.perf_counter()

    randomized_quicksort(
        randomized_array,
        0,
        len(randomized_array) - 1
    )

    randomized_time = time.perf_counter() - start_time

    return deterministic_time, randomized_time


# ==========================
# Main Program
# ==========================

print("Starting empirical analysis...\n")

# Use smaller sizes first to ensure everything works
sizes = [100, 500, 1000]

input_types = [
    "random",
    "sorted",
    "reverse"
]

results = []

for size in sizes:

    for data_type in input_types:

        print(f"Running: Size={size}, Type={data_type}")

        deterministic_time, randomized_time = benchmark(
            size,
            data_type
        )

        results.append([
            size,
            data_type,
            deterministic_time,
            randomized_time
        ])

        print(
            f"Completed: Size={size}, Type={data_type}"
        )

# Create DataFrame
results_df = pd.DataFrame(
    results,
    columns=[
        "Input_Size",
        "Input_Type",
        "Deterministic_Time",
        "Randomized_Time"
    ]
)

# Display results
print("\nPerformance Results")
print(results_df)

# Save results
results_df.to_csv(
    "results.csv",
    index=False
)

print("\nResults saved to results.csv")