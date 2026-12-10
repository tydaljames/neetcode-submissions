class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        print = lambda *args, **kwargs: None

        def dist(p1, p2):
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

        n = len(points)
        adjList = [[] for _ in range(n)]

        for i in range(n):
            p1 = points[i]
            for j in range(i + 1, n):
                p2 = points[j]
                adjList[i].append((dist(p1, p2), j))
                adjList[j].append((dist(p1, p2), i))


        heap = [(0, 0)]
        seen = set()
        total = 0
        

        while heap:
            dist, node = heapq.heappop(heap)

            if node in seen:
                continue

            print("~", dist, node)

            total += dist
            seen.add(node)
            if len(seen) == len(points):
                return total

            for cost, neighbor in adjList[node]:
                if neighbor in seen:
                    continue

                print(cost, neighbor)

                heapq.heappush(heap, (cost, neighbor))


        return total
