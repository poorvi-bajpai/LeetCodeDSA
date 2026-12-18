"""
LeetCode 974: Subarray Sums Divisible by K
------------------------------------------
Problem:
    Given an integer array `nums` and an integer `k`, return the number of
    non-empty continuous subarrays that have a sum divisible by `k`.

Approach (Prefix Sum + Hash Map):
    If two prefix sums leave the same remainder mod k, the subarray between
    them has a sum divisible by k. Store the frequency of each remainder seen
    so far so we can count all valid subarrays ending at index `i`.

Time Complexity:  O(n) - single pass with O(1) dictionary lookups.
Space Complexity: O(k) - at most k distinct remainders (0 to k-1) stored.
"""


def subarraysDivByK(nums, k):
    p = [0] * len(nums)
    count = 0
    # Initialize with {0: 1} to handle valid subarrays starting at index 0
    seen = {0: 1}

    for i in range(len(nums)):
        if i == 0:
            p[i] = nums[i]
        else:
            p[i] = p[i - 1] + nums[i]

        # Python's % always returns a non-negative remainder in [0, k-1] when k > 0
        rem = p[i] % k

        # Check frequency before updating so the current element doesn't pair with itself
        if rem in seen:
            count += seen[rem]
            seen[rem] += 1
        else:
            seen[rem] = 1

    return count


# Test cases
print(subarraysDivByK([4, 5, 0, -2, -3, 1], 5))  # Expected: 7 (classic example)
print(subarraysDivByK([5], 9))                   # Expected: 0 (no valid subarray)
print(subarraysDivByK([5], 5))                   # Expected: 1 (tests seen = {0: 1})
print(subarraysDivByK([0, 0, 0], 5))             # Expected: 6 (all subarrays divisible by 5)
print(subarraysDivByK([-4, 5], 5))               # Expected: 1 (tests negative modulo in Python)