"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        n = len(intervals)

        if n < 2:
            return n

        intervals.sort(key = lambda interval : interval.start)

        rooms = 1
        prevEnd = [intervals[0].end]
        heapq.heapify(prevEnd)

        for i in range(1, n):
            cur = intervals[i]
            if prevEnd[0] <= cur.start:
                heapq.heappop(prevEnd)
            else:            
                rooms += 1
    
            heapq.heappush(prevEnd, cur.end)

        return rooms

