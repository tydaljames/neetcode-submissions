class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        n = len(intervals)
        res = []

        for i in range(n):
            interval = intervals[i]

            if not newInterval:
                res.append(interval)
                continue

            if newInterval[1] < interval[0]:
                res.append(newInterval)
                newInterval = None

            elif newInterval[0] <= interval[1]:
                newInterval[0] = min(newInterval[0], interval[0])
                newInterval[1] = max(newInterval[1], interval[1])
                continue

            res.append(interval)

        if newInterval:
            res.append(newInterval)
        return res