class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = [[] for _ in range(n + 1)]

        for edge in times:
            start = edge[0]
            end = edge[1]
            time = edge[2]

            adjList[start].append((end, time))

        dist = [float('inf') for _ in range(n + 1)]
        dist[k] = 0
        dist[0] = -1
        heap = [(0, k)]

        while heap:
            cur = heapq.heappop(heap)
            time = cur[0]
            node = cur[1]

            if time > dist[node]:
                continue

            for candidate in adjList[node]:
                newnode = candidate[0]
                newtime = candidate[1]

                if time + newtime >= dist[newnode]:
                    continue

                dist[newnode] = time + newtime
                heapq.heappush(heap, (dist[newnode], newnode))


        return max(dist) if max(dist) != float('inf') else -1