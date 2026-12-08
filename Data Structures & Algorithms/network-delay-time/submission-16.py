class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = [[] for _ in range(n + 1)]

        for start, end, time in times:
            adjList[start].append((end, time))

        dist = [float('inf') for _ in range(n + 1)]
        dist[k] = 0
        heap = [(0, k)]
        seen = set()

        while heap:
            time, node = heapq.heappop(heap)

            if time > dist[node]:
                continue

            seen.add(node)
            if len(seen) == n:
                return time

            for neighbor, weight in adjList[node]:
                if time + weight >= dist[neighbor]:
                    continue

                dist[neighbor] = time + weight
                heapq.heappush(heap, (dist[neighbor], neighbor))

        res = max(dist[1:])
        return res if res != float('inf') else -1