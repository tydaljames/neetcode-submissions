class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda interval : interval[0])
        n = len(intervals)
        count = 0
        prevEnd = intervals[0][1]

        for start, end in intervals[1:]:
            # No overlap
            if prevEnd <= start:
                prevEnd = end
                continue

            # Overlap, remove latest end
            else:
                prevEnd = min(prevEnd, end)
                count += 1

        return count