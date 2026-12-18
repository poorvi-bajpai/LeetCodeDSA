def subarraysDivByK(nums,k):
        p = [0] * len(nums)
        count = 0
        seen = {0: 1}

        for i in range(len(nums)):
            if i == 0:
                p[i] = nums[i]
            else:
                p[i] = p[i - 1] + nums[i]

            rem = p[i] % k

            if rem in seen:
                count += seen[rem]
                seen[rem] += 1
            else:
                seen[rem] = 1

        return count
print(subarraysDivByK([4, 5, 0, -2, -3, 1], 5))  # Expected: 7 (classic example)
print(subarraysDivByK([5], 9))                   # Expected: 0 (no valid subarray)
print(subarraysDivByK([5], 5))                   # Expected: 1 (tests seen = {0: 1})
print(subarraysDivByK([0, 0, 0], 5))             # Expected: 6 (all subarrays divisible by 5)
print(subarraysDivByK([-4, 5], 5))               # Expected: 1 (tests negative modulo in Python)