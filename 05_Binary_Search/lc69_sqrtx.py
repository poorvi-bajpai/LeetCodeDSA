"""
LeetCode 69: Sqrt(x)
--------------------
Problem:
    Given a non-negative integer `x`, return the square root of `x` rounded
    down to the nearest integer. The returned integer should be non-negative
    as well. Do not use any built-in exponent function or operator.

Approach (Binary Search on Answer):
    Treat the range `[0, x]` as a sorted search space of possible answers.
    Calculate `mid` using `left + (right - left) // 2` to avoid integer
    overflow in fixed-width integer languages.
    - If `mid * mid == x`: exact square root found, return `mid`.
    - If `mid * mid > x`: `mid` is too large, discard the right half (`right = mid - 1`).
    - If `mid * mid < x`: `mid` is a valid floor candidate; save `ans = mid`
      and discard the left half (`left = mid + 1`) to search for a larger one.
    If no exact square root exists, return `ans` after the loop ends.

Time Complexity:  O(log x) - search space `[0, x]` is halved each iteration.
Space Complexity: O(1) - only pointer and answer variables used.
"""


def mySqrt(x: int) -> int:
    if x == 0:
        return 0
    else:
        left = 0
        right = x
        ans = 0

        while left <= right:
            mid = left + (right - left) // 2

            if mid * mid > x:
                right = mid - 1
            elif mid * mid < x:
                ans = mid
                left = mid + 1
            else:
                return mid

        return ans


# Test cases
print(mySqrt(0))   # 0
print(mySqrt(1))   # 1
print(mySqrt(4))   # 2
print(mySqrt(8))   # 2
print(mySqrt(10))  # 3
print(mySqrt(16))  # 4