class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda interval : interval[0])
        n = len(intervals)
        count = 0
        int1 = intervals[0]
        print(intervals)

        for i in range(1, n):
            int2 = intervals[i]

            # No overlap
            if int1[1] <= int2[0]:
                int1 = int2
                continue

            # Overlap, remove latest end
            else:
                int1 = [int2[0], min(int1[1], int2[1])]
                count += 1

        return count