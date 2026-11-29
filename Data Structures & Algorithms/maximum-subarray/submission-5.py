class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        total = 0
        maxTotal = nums[0]

        for num in nums:
            total = max(total + num, num)
            maxTotal = max(total, maxTotal)

        return maxTotal
        