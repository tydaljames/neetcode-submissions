class Solution:
    def canJump(self, nums: List[int]) -> bool:
        rem = 0
        n = len(nums)

        for num in nums[: n - 1]:
            rem = max(rem, num)
            if rem <= 0:
                return False

            rem -= 1

            
        return True