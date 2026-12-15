def subarray_sum(nums, k):
    p = [0] * len(nums)
    count = 0
    seen = {0: 1}
    for i in range(len(nums)):
        if i == 0:
            p[i] = nums[i]
        else:
            p[i] = p[i - 1] + nums[i]
        if (p[i] - k) in seen:
            count = count + seen[p[i] - k]
        if p[i] in seen:
            seen[p[i]] += 1
        else:
            seen[p[i]] = 1
    return count


# Call it directly like a normal Python function:
print(subarray_sum([1, 1, 1], 2))   # Output: 2
print(subarray_sum([1, 2, 3], 3))   # Output: 2
print(subarray_sum([1, -1, 0], 0))  # Output: 3