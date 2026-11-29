"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        n = len(intervals)
        if n == 0:
            return True
        intervals.sort(key = lambda i : i.start)

        prevEnd = intervals[0].end

        for interval in intervals[1:]:
            print(interval.start, interval.end, prevEnd)

            if prevEnd > interval.start:
                return False
            prevEnd = interval.end

        return True
