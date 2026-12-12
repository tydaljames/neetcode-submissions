class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        total = len(nums)

        for i in range(len(nums)):
            total -= nums[i]
            total += i

        return total