class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        def compDist(p1, p2):
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

        print = lambda *args, **kwargs: None

        n = len(points)
        adjList = [[] for _ in range(n)]
        # points.sort()

        for i in range(n):
            p1 = points[i]
            for j in range(n):
                if i == j:
                    continue
                p2 = points[j]
                dist = compDist(p1, p2)
                adjList[i].append((j, dist))
        
        print(adjList)
        heap = [(0, 0)]
        lowest = [float('inf') for _ in range(n)]
        lowest[0] = 0

        seen = set()

        while heap:
            w1, node = heapq.heappop(heap)


            print("next node:", node, w1)

            seen.add(node)
            if len(seen) == n:
                break

            for neighbor, w2 in adjList[node]:
                if w2 >= lowest[neighbor] or neighbor in seen:
                    continue

                lowest[neighbor] = w2
                print("~ neighbor", neighbor, w2)
                heapq.heappush(heap, (w2, neighbor))
                # seen.add(neighbor)

        print(lowest)
        return sum(lowest)

