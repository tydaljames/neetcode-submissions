class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        n = len(intervals)
        res = []
        intervals.sort()
        int1 = intervals[0]

        for i in range(1, n):
            int2 = intervals[i]

            # No overlaps
            if int1[1] < int2[0]:
                res.append(int1)
                int1 = int2
            else:
                int1 = [min(int1[0], int2[0]), max(int1[1], int2[1])]
            

        return res + [int1]