class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums) - 1

        def dfs(i):
            if i >= n:
                print("Took iExit")
                return 0

            dist = nums[i] + i
            # localMin = float('inf')
            maxDist = dist
            # print("~", i, dist)
            for j in range(dist, i, -1):
                # print(i, j)
                if j >= n:
                    print("Took jExit")
                    return 1
                jDist = nums[j] + j
                
                maxDist = max(jDist, maxDist)
                # localMin = min(dfs(j) + 1, localMin)
            # return localMin

            print("Found longest")
            return dfs(maxDist) + 2

        return dfs(0)