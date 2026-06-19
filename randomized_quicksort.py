"""
Assignment 5: Randomized Quicksort

Author: Sai Prasanth
Date: June 2026

Description:
This program implements Randomized Quicksort.
A random pivot is selected before partitioning,
which helps reduce the likelihood of worst-case
performance.
"""

import random


def randomized_partition(arr, low, high):
    """
    Partition the array using a randomly selected pivot.

    Parameters:
        arr (list): Array to sort
        low (int): Starting index
        high (int): Ending index

    Returns:
        int: Final pivot position
    """

    # Select a random index within the current subarray
    random_index = random.randint(low, high)

    # Move the random pivot to the end
    arr[random_index], arr[high] = arr[high], arr[random_index]

    # Use the moved element as the pivot
    pivot = arr[high]

    i = low - 1

    # Partition process
    for j in range(low, high):

        if arr[j] <= pivot:

            i += 1

            arr[i], arr[j] = arr[j], arr[i]

    # Place pivot in correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def randomized_quicksort(arr, low, high):
    """
    Recursively sort an array using Randomized Quicksort.

    Parameters:
        arr (list): Array to sort
        low (int): Starting index
        high (int): Ending index
    """

    if low < high:

        # Partition using a random pivot
        pivot_index = randomized_partition(arr, low, high)

        # Sort left partition
        randomized_quicksort(arr, low, pivot_index - 1)

        # Sort right partition
        randomized_quicksort(arr, pivot_index + 1, high)


# Driver code
if __name__ == "__main__":

    sample_data = [34, 7, 23, 32, 5, 62]

    print("Original Array:")
    print(sample_data)

    randomized_quicksort(sample_data, 0, len(sample_data) - 1)

    print("\nSorted Array:")
    print(sample_data)