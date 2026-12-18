"""
LeetCode 1248: Count Number of Nice Subarrays
---------------------------------------------
Problem:
    Given an array of integers `nums` and an integer `k`, return the number of
    continuous subarrays that contain exact `k` odd numbers.

Approach (Prefix Sum + Hash Map):
    Transform each element using `nums[i] % 2` so odd numbers become `1` and
    even numbers become `0`. The prefix sum `p[i]` then tracks the total count
    of odd numbers seen up to index `i`. Store the frequency of each prefix sum
    in `seen` and check `p[i] - k` to count all nice subarrays ending at `i`.

Time Complexity:  O(n) - single pass with O(1) dictionary lookups.
Space Complexity: O(n) - in the worst case, all prefix sums are distinct.
"""


def numberOfSubarrays(nums, k):
    p = [0] * len(nums)
    count = 0
    # Initialize with {0: 1} to handle nice subarrays starting at index 0
    seen = {0: 1}

    for i in range(len(nums)):
        # Use % 2 so odd -> 1 and even -> 0 (evens do not cancel out odds)
        if i == 0:
            p[0] = nums[0] % 2
        else:
            p[i] = p[i - 1] + (nums[i] % 2)

        # Check before updating `seen` so the current prefix doesn't pair with itself
        if p[i] - k in seen:
            count += seen[p[i] - k]

        # Always record the current prefix sum for future indices to match against
        if p[i] in seen:
            seen[p[i]] += 1
        else:
            seen[p[i]] = 1

    return count


# Test cases
print(numberOfSubarrays([9, 5, 2], 1))        # Expected: 3
print(numberOfSubarrays([1, 1, 2, 1, 1], 3))  # Expected: 2
print(numberOfSubarrays([2, 4, 6], 1))        # Expected: 0