"""
LeetCode 33: Search in Rotated Sorted Array

Problem:
    There is an integer array `nums` sorted in ascending order (with distinct
    values) that is possibly left rotated at an unknown pivot index.
    Given `nums` after the possible rotation and an integer `target`, return
    the index of `target` if it is in `nums`, or -1 if it is not in `nums`.
    You must write an algorithm with O(log n) runtime complexity.

Approach (Find Pivot + Binary Search on Chosen Half):
    1. Find the pivot index (the smallest element in the array) using binary
       search: compare `nums[mid]` with `nums[right]`.
       - If `nums[mid] > nums[right]`, the drop is strictly to the right
         (`left = mid + 1`).
       - Otherwise, the drop is at `mid` or to the left (`right = mid`).
    2. Reset `left` and `right`, then check whether `target` falls inside the
       right sorted half (`nums[pivot] <= target <= nums[right]`).
       - If yes, search `[pivot ... end]` (`left = pivot`).
       - Otherwise, search `[0 ... pivot - 1]` (`right = pivot - 1`).
    3. Run a standard binary search on that chosen sorted half.

Time Complexity:
    O(log n) - Two sequential binary search passes over the array of length n.

Space Complexity:
    O(1) - Only a constant number of pointer variables are used.
"""


def search(nums, target):
    # Step 1: Find the pivot (index of the smallest element)
    left = 0
    right = len(nums) - 1
    while left < right:
        mid = left + (right - left) // 2
        if nums[right] < nums[mid]:
            left = mid + 1
        else:
            right = mid

    pivot = left

    # Step 2: Choose the correct sorted half
    left = 0
    right = len(nums) - 1
    if nums[pivot] <= target <= nums[right]:
        left = pivot
    else:
        right = pivot - 1

    # Step 3: Binary search on the chosen half
    while left <= right:
        mid = left + (right - left) // 2
        if target == nums[mid]:
            return mid
        elif target > nums[mid]:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# Test Cases
print(search([4, 5, 6, 7, 0, 1, 2], 0))  # Expected: 4
print(search([4, 5, 6, 7, 0, 1, 2], 3))  # Expected: -1
print(search([1], 0))                    # Expected: -1
print(search([4, 5, 6, 7, 0, 1, 2], 6))  # Expected: 2
print(search([4, 5, 6, 7, 0, 1, 2], 2))  # Expected: 6 (last element)
print(search([1, 2, 3, 4, 5], 3))        # Expected: 2 (not rotated)