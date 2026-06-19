# MSCS532 Assignment 5: Quicksort Implementation

## Overview
This project implements the Quicksort algorithm in Python and analyzes its performance. Quicksort is a divide-and-conquer sorting algorithm that selects a pivot element and partitions the array into subarrays that are recursively sorted.

## Features
- Implementation of Quicksort algorithm
- Randomized pivot selection for improved performance
- Analysis of time complexity (best, average, and worst case)
- Demonstration using sample input arrays

## Algorithm Description
Quicksort works by:
1. Selecting a pivot element from the array
2. Partitioning the array into elements less than and greater than the pivot
3. Recursively applying the same process to subarrays

Time Complexity:
- Best case: O(n log n)
- Average case: O(n log n)
- Worst case: O(n²)

## Files Included
- `quicksort.py` → Main implementation of the algorithm
- `README.md` → Project documentation

## How to Run
Make sure Python is installed, then run:

```bash
python quicksort.py