class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        n = len(intervals)
        res = []
        intervals.sort(key = lambda i : i[0])
        
        for i in range(1, n):
            int1 = intervals[i - 1]
            int2 = intervals[i]

            if int1[1] < int2[0]:
                res.append(int1)
            else:
                intervals[i] = [min(int1[0], int2[0]), max(int1[1], int2[1])]

        return res + [intervals[n - 1]]