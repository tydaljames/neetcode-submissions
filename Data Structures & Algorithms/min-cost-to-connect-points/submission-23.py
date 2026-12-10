class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        def compDist(p1, p2):
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

        n = len(points)
        adjList = [[] for _ in range(n)]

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

            p1 = points[node]
            for neighbor in range(n):
                if node == neighbor or neighbor in seen:
                    continue
                p2 = points[neighbor]
                w2 = compDist(p1, p2)

                if w2 >= lowest[neighbor]:
                    continue

                # adjList[node].append((dist, j))

            # for w2, neighbor in adjList[node]:
            #     if neighbor in seen or w2 >= lowest[neighbor]:
            #         continue

                lowest[neighbor] = w2
                heapq.heappush(heap, (w2, neighbor))

        return total

