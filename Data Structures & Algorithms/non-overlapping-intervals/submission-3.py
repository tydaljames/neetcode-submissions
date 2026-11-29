class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda interval : interval[0])
        n = len(intervals)
        count = 0
        prevEnd = intervals[0][1]

        for i in range(1, n):
            int2 = intervals[i]

            # No overlap
            if prevEnd <= int2[0]:
                prevEnd = int2[1]
                continue

            # Overlap, remove latest end
            else:
                prevEnd = min(prevEnd, int2[1])
                count += 1

        return count