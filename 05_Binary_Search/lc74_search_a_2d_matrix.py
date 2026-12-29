"""
LeetCode 74: Search a 2D Matrix

Problem:
    You are given an m x n integer matrix where:
    - Each row is sorted in non-decreasing order.
    - The first integer of each row is greater than the last integer of the
      previous row.
    Given an integer `target`, return True if `target` is in `matrix`, or
    False otherwise. You must write a solution in O(log(m * n)) time.

Approach (Treat 2D Matrix as a Virtual 1D Sorted Array):
    Because every row continues in sorted order from the previous row, all
    `m * n` elements form one single sorted list conceptually.
    Instead of actually flattening the matrix (which would take O(m * n) extra
    space), we run normal binary search from index `0` to `(m * n) - 1` and
    convert each 1D index `mid` into 2D coordinates `(row, col)`:
        - row = mid // n   (how many full rows of size `n` fit before `mid`)
        - col = mid % n    (how many steps into the current row `mid` is)

Time Complexity:
    O(log(m * n)) - Standard binary search over all m * n elements.

Space Complexity:
    O(1) - No extra matrix or array is created.
"""


def search_matrix(matrix, target):
    # `m` is the number of rows (how many inner lists are in `matrix`)
    m = len(matrix)
    # `n` is the number of columns (how many elements are in one row)
    n = len(matrix[0])

    # Imagine flattening the 2D matrix into one single 1D sorted array:
    # For a 3x4 matrix (m=3, n=4), total elements = 12, so indices are 0 to 11.
    left = 0
    right = (m * n) - 1

    while left <= right:
        # Standard binary search mid in the virtual 1D array (0 to 11)
        mid = left + (right - left) // 2

        # Convert 1D index `mid` -> 2D coordinates (row, col)
        # We ALWAYS divide/mod by `n` (number of columns), NOT `m` (rows),
        # because every row holds `n` elements.
        #
        # Quick example with a 3x4 matrix (n = 4 columns per row):
        #   Row 0: [ 1,  3,  5,  7]  -> 1D indices:  0,  1,  2,  3
        #   Row 1: [10, 11, 16, 20]  -> 1D indices:  4,  5,  6,  7
        #   Row 2: [23, 30, 34, 60]  -> 1D indices:  8,  9, 10, 11
        #
        # If mid = 5:
        #   row = 5 // 4 = 1  (1 full row of 4 elements is skipped -> Row 1)
        #   col = 5 % 4  = 1  (remainder 1 -> 2nd element in Row 1, value 11)
        row = mid // n
        col = mid % n
        mid_val = matrix[row][col]

        if target == mid_val:
            return True
        elif target < mid_val:
            right = mid - 1
        else:
            left = mid + 1

    return False


# Test Cases
matrix_1 = [
    [1, 3, 5, 7],
    [10, 11, 16, 20],
    [23, 30, 34, 60],
]
print(search_matrix(matrix_1, 3))    # Expected: True
print(search_matrix(matrix_1, 13))   # Expected: False
print(search_matrix(matrix_1, 11))   # Expected: True (mid = 5 -> row 1, col 1)
print(search_matrix(matrix_1, 60))   # Expected: True (last element)
print(search_matrix([[1]], 1))       # Expected: True (single element)