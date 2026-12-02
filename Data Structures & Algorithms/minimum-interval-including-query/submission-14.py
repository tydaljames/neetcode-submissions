class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        print = lambda *args, **kwargs: None
        n = len(queries)
        right = len(intervals)
        
        intervals.sort()
        minLen = [-1] * n

        queries = sorted((val, idx) for idx, val in enumerate(queries))

        heap = []
        heapq.heapify(heap)

        left = 0
        marker = 0
        for q in queries:
            point = q[0]
            idx = q[1]

            while left < right and point > intervals[left][1]:
                left += 1
                continue

            while left < right and point >= intervals[left][0]:
                start = intervals[left][0]
                end = intervals[left][1]

                if point > end:
                    left += 1
                    continue

                heapq.heappush(heap, (end - start + 1, left))
                left += 1

            while heap:
                candidate = heap[0]
                interval = intervals[candidate[1]]
                end = interval[1]

                if point > end:
                    heapq.heappop(heap)
                else:
                    minLen[idx] = candidate[0]
                    break

        return minLen                    