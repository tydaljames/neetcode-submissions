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

            # print("~ q:", point)

            while left < right and point > intervals[left][1]:
                # print("skipped", left, point)
                left += 1
                continue

            # marker = left

            while left < right and point >= intervals[left][0]:
                start = intervals[left][0]
                end = intervals[left][1]
                # print(left, marker)

                if point > end:
                    left += 1
                    continue

                heapq.heappush(heap, (end - start + 1, left))

                # minLen[idx] = min(end - start + 1, minLen[idx])
                left += 1

            # if minLen[idx] == float('inf'):
            #     minLen[idx] = -1

            print("Start heapy")
            while heap:
                candidate = heap[0]
                interval = intervals[candidate[1]]
                end = interval[1]

                print(point, heap, candidate, interval, end)
                if point > end:
                    heapq.heappop(heap)
                else:
                    minLen[idx] = candidate[0]
                    break

            # left = marker



        return minLen                    