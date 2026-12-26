"""
LeetCode 35: Search Insert Position
-----------------------------------
Problem:
    Given a sorted array of distinct integers `nums` and a target value,
    return the index if the target is found. If not, return the index where
    it would be if it were inserted in order.

Approach (Binary Search):
    Use standard binary search with `while left <= right`.
    If `target` is found, return `mid`. If the loop finishes without a match,
    the pointers have crossed (`left > right`), and `left` sits on the exact
    index where `target` should be inserted to keep `nums` sorted.

Time Complexity:  O(log n) - search space is halved each iteration.
Space Complexity: O(1) - only pointer variables used.
"""


def searchInsert(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if target < nums[mid]:
            right = mid - 1
        elif target > nums[mid]:
            left = mid + 1
        else:
            return mid

    # Loop ended with left > right: left is the exact insert position
    return left


# Test cases
print(searchInsert([1, 3, 5, 6], 5))  # Expected: 2 (target found in array)
print(searchInsert([1, 3, 5, 6], 2))  # Expected: 1 (insert in the middle)
print(searchInsert([1, 3, 5, 6], 7))  # Expected: 4 (insert at the very end)
print(searchInsert([1, 3, 5, 6], 0))  # Expected: 0 (insert at the very beginning)
print(searchInsert([1], 0))           # Expected: 0 (single element, insert before)
print(searchInsert([1], 2))           # Expected: 1 (single element, insert after)