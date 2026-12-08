class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = [[] for _ in range(n + 1)]

        for start, end, time in times:
            adjList[start].append((end, time))

        dist = [float('inf') for _ in range(n + 1)]
        dist[k] = 0
        heap = [(0, k)]

        while heap:
            time, node = heapq.heappop(heap)

            if time > dist[node]:
                continue

            for newnode, newtime in adjList[node]:

                if time + newtime >= dist[newnode]:
                    continue

                dist[newnode] = time + newtime
                heapq.heappush(heap, (dist[newnode], newnode))

        res = max(dist[1:])
        return res if res != float('inf') else -1