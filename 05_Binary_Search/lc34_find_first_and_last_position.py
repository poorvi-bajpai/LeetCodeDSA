"""
LeetCode 34: Find First and Last Position of Element in Sorted Array

Problem:
    Given an array of integers `nums` sorted in non-decreasing order, find the
    starting and ending position of a given `target` value.
    If `target` is not found in the array, return [-1, -1].
    You must write an algorithm with O(log n) runtime complexity.

Approach (Two-Pass Binary Search):
    Run two separate binary searches on the sorted array:
    1. First pass (leftmost boundary): When `nums[mid] == target`, record
       `first = mid` and continue searching the left half (`right = mid - 1`).
    2. Second pass (rightmost boundary): Reset `left` and `right`. When
       `nums[mid] == target`, record `last = mid` and continue searching the
       right half (`left = mid + 1`).
    Initialize both `first` and `last` to -1 so missing targets or empty arrays
    naturally return [-1, -1].

Time Complexity:
    O(log n) - Two binary search passes over the array of length n.

Space Complexity:
    O(1) - Only a constant number of pointer and result variables are used.
"""


def search_range(nums, target):
    first = -1
    last = -1

    # Pass 1: find the FIRST (leftmost) occurrence
    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if target < nums[mid]:
            right = mid - 1
        elif target > nums[mid]:
            left = mid + 1
        else:
            first = mid
            right = mid - 1

    # Pass 2: find the LAST (rightmost) occurrence
    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if target < nums[mid]:
            right = mid - 1
        elif target > nums[mid]:
            left = mid + 1
        else:
            last = mid
            left = mid + 1

    return [first, last]


# Test Cases
print(search_range([5, 7, 7, 8, 8, 10], 8))   # Expected: [3, 4]
print(search_range([5, 7, 7, 8, 8, 10], 6))   # Expected: [-1, -1]
print(search_range([], 0))                    # Expected: [-1, -1]
print(search_range([5, 7, 7, 8, 8, 10], 10))  # Expected: [5, 5]
print(search_range([8, 8, 8, 8], 8))          # Expected: [0, 3]