class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        def compDist(p1, p2):
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

        n = len(points)
        adjList = [[] for _ in range(n)]

        for i in range(n):
            p1 = points[i]
            for j in range(i + 1, n):
                p2 = points[j]
                dist = compDist(p1, p2)
                adjList[i].append((dist, j))
                adjList[j].append((dist, i))

        total = 0
        seen = set()
        heap = [(0, 0)]
        lowest = [float('inf')] * n

        while heap:
            w1, node = heapq.heappop(heap)

            if node in seen:
                continue

            seen.add(node)
            total += w1

            if len(seen) == n:
                return total

            for w2, neighbor in adjList[node]:
                if neighbor in seen or w2 >= lowest[neighbor]:
                    continue

                lowest[neighbor] = w2
                heapq.heappush(heap, (w2, neighbor))

        return total

