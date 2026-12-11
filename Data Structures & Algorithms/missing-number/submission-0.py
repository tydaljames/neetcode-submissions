class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        actual = 0
        expected = 0

        for i in range(len(nums)):
            actual += nums[i]
            expected += i + 1


        return expected - actual