class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        def compDist(p1, p2):
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

        print = lambda *args, **kwargs: None

        n = len(points)
        adjList = [[] for _ in range(n)]

        for i in range(n):
            p1 = points[i]
            for j in range(i + 1, n):
                p2 = points[j]
                dist = compDist(p1, p2)
                adjList[i].append((dist, j))
                adjList[j].append((dist, i))

        
        # lowest = [float('inf') for _ in range(n)]
        # lowest[0] = 0


        total = 0
        seen = set()
        heap = [(0, 0)]


        while heap:
            w1, node = heapq.heappop(heap)

            if node in seen:
                continue

            seen.add(node)
            total += w1

            # if len(seen) == n:
            #     break

            for w2, neighbor in adjList[node]:
                if neighbor in seen:
                    continue

                # if w2 >= lowest[neighbor]:
                #     continue

                # lowest[neighbor] = w2
                print("~ neighbor", neighbor, w2)
                heapq.heappush(heap, (w2, neighbor))
                # seen.add(neighbor)

        # print(lowest)
        return total

