class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        print = lambda *args, **kwargs: None
        n = len(queries)
        m = len(intervals)
        result = {}
        intervals.sort(key = lambda x: x[0])
        heap = []

        # queries = sorted((idx, val) for val, idx in enumerate(queries))

        i = 0

        for q in sorted(queries):
            print("at q", q)
            while i < m and q > intervals[i][1]:
                i += 1
                continue

            while i < m:
                interval = intervals[i]
                start = interval[0]
                end = interval[1]

                if q < start:
                    break
                
                heapq.heappush(heap, (end - start + 1, i))
                print(heap, (end - start + 1, i))
                i += 1

            result[q] = -1
                
            while heap:
                interval = intervals[heap[0][1]]
                print("int", interval)

                if q > interval[1]:
                    heapq.heappop(heap)
                else:
                    result[q] = heap[0][0]
                    break


        print(result)
        return [result[q] for q in queries]