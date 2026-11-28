class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        n = len(intervals)
        res = []

        for i in range(n):
            interval = intervals[i]

            if not newInterval:
                res.append(interval)
                continue

            s1 = interval[0]
            e1 = interval[1]
            s2 = newInterval[0]
            e2 = newInterval[1]
            
            if e2 < s1:
                res.append(newInterval)
                newInterval = None

            # if ((s2 >= s1 and s2 <= e1) or
            #     (e2 >= s1 and e2 <= e1) or
            #     (s2 <= s1 and e2 >= e1)):
            elif s2 <= e1:
                newInterval[0] = min(s1, s2)
                newInterval[1] = max(e1, e2)
                continue


            res.append(interval)

        if newInterval:
            res.append(newInterval)
        return res