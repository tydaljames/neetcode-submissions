class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums) - 1
        jumps = 0
        left = 0
        right = 0

        while right < n:
            maxJump = 0

            for i in range(left, right + 1):
                maxJump = max(nums[i] + i, maxJump)

            left = right + 1
            right = maxJump
            jumps += 1

        return jumps
        