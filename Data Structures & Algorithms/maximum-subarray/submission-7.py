class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        total = 0
        maxTotal = nums[0]

        for num in nums:
            total = max(total, 0) + num
            maxTotal = max(total, maxTotal)

        return maxTotal
        