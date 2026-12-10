class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = [[] for _ in range(n + 1)]

        for start, end, time in times:
            adjList[start].append((time, end))

        heap = [(0, k)]
        dist = [float('inf')] * (n + 1 )

        print(dist)


        while heap:
            w1, node = heapq.heappop(heap)

            if w1 >= dist[node]:
                continue
            dist[node] = w1

            print(node, w1)

            for w2, neighbor in adjList[node]:
                if w1 + w2 >= dist[neighbor]:
                    continue

                heapq.heappush(heap, (w1 + w2, neighbor))


        res = max(dist[1:])
        return res if res != float('inf') else -1

