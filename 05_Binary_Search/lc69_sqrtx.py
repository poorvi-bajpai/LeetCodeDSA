"""
LeetCode 69: Sqrt(x)
--------------------
Problem:
    Given a non-negative integer `x`, return the square root of `x` rounded
    down to the nearest integer. The returned integer should be non-negative
    as well. Do not use any built-in exponent function or operator.

Approach (Binary Search on Answer):
    Treat the range `[0, x]` as a sorted search space of possible answers.
    Calculate `mid` using `left + (right - left) // 2` to avoid overflow.
    If `mid * mid > x`, discard the right half (`right = mid - 1`).
    If `mid * mid < x`, save `ans = mid` as a valid floor candidate and
    discard the left half (`left = mid + 1`). If equal, return `mid`.

Time Complexity:  O(log x) - search space is halved each iteration.
Space Complexity: O(1) - only pointer and answer variables used.
"""


def my_sqrt(x):
    if x == 0:
        return 0

    left = 0
    right = x
    ans = 0

    while left <= right:
        # Use left + (right - left) // 2 to avoid integer overflow
        mid = left + (right - left) // 2

        if mid * mid > x:
            right = mid - 1
        elif mid * mid < x:
            # Save current valid floor candidate before searching higher
            ans = mid
            left = mid + 1
        else:
            return mid

    return ans


# Test cases
print(my_sqrt(0))   # Expected: 0
print(my_sqrt(1))   # Expected: 1
print(my_sqrt(4))   # Expected: 2
print(my_sqrt(8))   # Expected: 2
print(my_sqrt(10))  # Expected: 3
print(my_sqrt(16))  # Expected: 4