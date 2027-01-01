"""
LeetCode 278: First Bad Version
-------------------------------
Problem:
    Given `n` versions `[1, 2, ..., n]` and an API `isBadVersion(version)`,
    find the first bad version that causes all following versions to be bad.
    Minimize the number of calls to the API.

Approach (Binary Search):
    Since every version after the first bad version is also bad, the versions
    follow a sorted pattern: [Good, Good, ..., Bad, Bad].
    Using Binary Search, check `mid`:
    - If `mid` is bad, the first bad version is `mid` or to the left (`right = mid`).
    - If `mid` is good, the first bad version must be to the right (`left = mid + 1`).

Time Complexity:  O(log n) - search space is halved each iteration.
Space Complexity: O(1) - only constant pointer variables are used.
"""


def is_bad_version(version, bad):
    # Local mock of LeetCode's hidden API so this runs in VS Code
    return version >= bad


def first_bad_version(n, bad):
    left = 1
    right = n

    while left < right:
        mid = left + (right - left) // 2

        if is_bad_version(mid, bad):
            # mid is bad, so keep it in the search space
            right = mid
        else:
            # mid is good, so discard mid and everything before it
            left = mid + 1

    # Loop stops when left == right, pointing to the first bad version
    return left


# Test cases
print(first_bad_version(5, 4))   # Expected: 4
print(first_bad_version(1, 1))   # Expected: 1
print(first_bad_version(10, 7))  # Expected: 7