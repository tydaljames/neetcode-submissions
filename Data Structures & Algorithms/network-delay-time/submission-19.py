class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = [[] for _ in range(n + 1)]

        for start, end, time in times:
            adjList[start].append((end, time))

        dist = [float('inf') for _ in range(n + 1)]
        dist[k] = 0
        heap = [(0, k)]
        seen = 0

        while heap:
            time, node = heapq.heappop(heap)

            if time > dist[node]:
                continue

            seen += 1
            if seen == n:
                return time

            for neighbor, weight in adjList[node]:
                newtime = time + weight
                if newtime >= dist[neighbor]:
                    continue

                dist[neighbor] = newtime
                heapq.heappush(heap, (dist[neighbor], neighbor))

        return -1