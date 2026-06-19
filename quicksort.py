"""
Assignment 5: Quicksort Algorithm Implementation

Author: Your Name
Course: CS XXX
Date: June 2026

Description:
This program implements the deterministic version of the Quicksort
algorithm. The last element in the subarray is selected as the pivot.
The algorithm recursively partitions and sorts the array.
"""


def partition(arr, low, high):
    """
    Partition the array around a pivot.

    Parameters:
        arr (list): Array to be sorted
        low (int): Starting index of the subarray
        high (int): Ending index of the subarray

    Returns:
        int: Final position of the pivot element
    """

    # Select the last element as the pivot
    pivot = arr[high]

    # Index of smaller element
    i = low - 1

    # Compare each element with the pivot
    for j in range(low, high):

        # If current element is less than or equal to pivot
        if arr[j] <= pivot:

            i += 1

            # Swap elements
            arr[i], arr[j] = arr[j], arr[i]

    # Place pivot in its correct sorted position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def quicksort(arr, low, high):
    """
    Recursively sort the array using Quicksort.

    Parameters:
        arr (list): Array to sort
        low (int): Starting index
        high (int): Ending index
    """

    # Continue only if the subarray contains more than one element
    if low < high:

        # Partition the array and get pivot position
        pivot_index = partition(arr, low, high)

        # Recursively sort elements before pivot
        quicksort(arr, low, pivot_index - 1)

        # Recursively sort elements after pivot
        quicksort(arr, pivot_index + 1, high)


# Driver code for testing
if __name__ == "__main__":

    sample_data = [34, 7, 23, 32, 5, 62]

    print("Original Array:")
    print(sample_data)

    quicksort(sample_data, 0, len(sample_data) - 1)

    print("\nSorted Array:")
    print(sample_data)