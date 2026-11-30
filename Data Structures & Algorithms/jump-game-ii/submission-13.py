class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums) - 1

        def dfs(i):
            if i >= n:
                return 0

            dist = nums[i] + i
            maxDist = dist
            for j in range(dist, i, -1):
                if j >= n:
                    return 1
                jDist = nums[j] + j
                
                maxDist = max(jDist, maxDist)

            print("Found longest")
            return dfs(maxDist) + 2

        return dfs(0)