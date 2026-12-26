"""
LeetCode 367: Valid Perfect Square
----------------------------------
Problem:
    Given a positive integer `num`, return `True` if `num` is a perfect square
    or `False` otherwise. Do not use any built-in library function such as `sqrt`.

Approach (Binary Search on Answer):
    Treat `[0, num]` as a sorted range of candidate square roots.
    Calculate `mid` using `left + (right - left) // 2` and compare
    `mid * mid` with `num`. Discard the right half if too big, discard the
    left half if too small, and return `True` on an exact match.

Time Complexity:  O(log n) - search space is halved each iteration.
Space Complexity: O(1) - only pointer variables used.
"""


def is_perfect_square(num):
    left = 0
    right = num

    while left <= right:
        # Use left + (right - left) // 2 to avoid integer overflow
        mid = left + (right - left) // 2

        if mid * mid > num:
            right = mid - 1
        elif mid * mid < num:
            left = mid + 1
        else:
            return True

    return False


# Test cases
print(is_perfect_square(1))   # Expected: True
print(is_perfect_square(16))  # Expected: True
print(is_perfect_square(14))  # Expected: False
print(is_perfect_square(25))  # Expected: True
print(is_perfect_square(26))  # Expected: False