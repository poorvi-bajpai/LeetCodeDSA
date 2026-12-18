"""
LeetCode 525: Contiguous Array
------------------------------
Problem:
    Given a binary array `nums` containing only 0s and 1s, return the maximum
    length of a contiguous subarray with an equal number of 0 and 1.

Approach (Prefix Sum + Hash Map):
    Treat every `0` as `-1` and every `1` as `+1`. Equal numbers of 0s and 1s
    then correspond to a subarray with sum `0`, which happens whenever the
    same prefix sum appears twice. Store the earliest index of each prefix sum
    to maximize the subarray length `i - seen[p[i]]`.

Time Complexity:  O(n) - single pass with O(1) dictionary lookups.
Space Complexity: O(n) - in the worst case, all prefix sums are distinct.
"""


def findMaxLength(nums):
    p = [0] * len(nums)
    # Initialize with {0: -1} to handle balanced subarrays starting at index 0
    seen = {0: -1}
    maxlen = 0

    for i in range(len(nums)):
        # Transform 0 -> -1 so an equal count of 0s and 1s gives a net sum of 0
        val = -1 if nums[i] == 0 else 1
        if i == 0:
            p[0] = val
        else:
            p[i] = p[i - 1] + val

        if p[i] in seen:
            # Do NOT overwrite seen[p[i]]: keeping the earliest index maximizes length
            maxlen = max(maxlen, i - seen[p[i]])
        else:
            seen[p[i]] = i

    return maxlen


# Test cases
print(findMaxLength([0, 1]))                    # Expected: 2
print(findMaxLength([0, 1, 0]))                 # Expected: 2
print(findMaxLength([0, 1, 0, 1, 1, 1, 0, 0]))  # Expected: 8
