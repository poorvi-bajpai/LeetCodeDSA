"""
LeetCode 523: Continuous Subarray Sum
-------------------------------------
Problem:
    Given an integer array `nums` and an integer `k`, return True if `nums`
    has a continuous subarray of length >= 2 whose sum is a multiple of `k`.

Approach (Prefix Sum + Hash Map):
    If two prefix sums leave the same remainder mod k, the subarray between
    them has a sum divisible by k. Store the earliest index of each remainder
    to maximize subarray length and check if `i - seen[rem] >= 2`.

Time Complexity:  O(n) - single pass with O(1) dictionary lookups.
Space Complexity: O(min(n, k)) - at most k distinct remainders stored.
"""


def checkSubarraySum(nums, k):
    p = [0] * len(nums)
    # Initialize with {0: -1} to handle valid subarrays starting at index 0
    seen = {0: -1}

    for i in range(len(nums)):
        if i == 0:
            p[i] = nums[0]
        else:
            p[i] = p[i - 1] + nums[i]

        rem = p[i] % k

        if rem in seen:
            # Do NOT overwrite seen[rem]: keeping the earliest index maximizes length
            if i - seen[rem] >= 2:
                return True
        else:
            seen[rem] = i

    return False


# Test cases
print(checkSubarraySum([23, 2, 4, 6, 7], 6))   # Expected: True  ([2, 4] sum = 6)
print(checkSubarraySum([23, 2, 6, 4, 7], 6))   # Expected: True  (entire array sum = 42)
print(checkSubarraySum([23, 2, 6, 4, 7], 13))  # Expected: False
print(checkSubarraySum([2, 4], 6))             # Expected: True  (valid from index 0)
print(checkSubarraySum([6], 6))                # Expected: False (length is only 1)
print(checkSubarraySum([1, 0, 0], 5))          # Expected: True  (keeps earliest index)
print(checkSubarraySum([0, 0], 1))             # Expected: True  (0 is a multiple of k)