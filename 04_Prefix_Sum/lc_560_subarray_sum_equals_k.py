"""
LeetCode 560: Subarray Sum Equals K
-----------------------------------
Problem:
    Given an integer array `nums` and an integer `k`, return the total number
    of continuous subarrays whose sum equals `k`.

Approach (Prefix Sum + Hash Map):
    If `p[i] - p[j] == k`, then the subarray from `j + 1` to `i` sums to `k`.
    Rearranging gives `p[j] == p[i] - k`. Store the frequency of each prefix
    sum seen so far so we can count all valid subarrays ending at index `i`.

Time Complexity:  O(n) - single pass with O(1) dictionary lookups.
Space Complexity: O(n) - in the worst case, all prefix sums are distinct.
"""


def subarray_sum(nums, k):
    p = [0] * len(nums)
    count = 0
    # Initialize with {0: 1} to handle valid subarrays starting at index 0
    seen = {0: 1}

    for i in range(len(nums)):
        if i == 0:
            p[i] = nums[i]
        else:
            p[i] = p[i - 1] + nums[i]

        # Check before updating `seen` to avoid self-pairing when k == 0
        if (p[i] - k) in seen:
            count = count + seen[p[i] - k]

        if p[i] in seen:
            seen[p[i]] += 1
        else:
            seen[p[i]] = 1

    return count


# Test cases
print(subarray_sum([1, 1, 1], 2))   # Expected: 2
print(subarray_sum([1, 2, 3], 3))   # Expected: 2
print(subarray_sum([1, -1, 0], 0))  # Expected: 3