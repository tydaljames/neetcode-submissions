class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)

        heap = [(0, 0)]
        seen = set()
        total = 0
        

        while heap:
            dist, node = heapq.heappop(heap)

            if node in seen:
                continue

            total += dist
            seen.add(node)

            if len(seen) == len(points):
                return total

            p1 = points[node]
            for neighbor in range(n):
                if node == neighbor:
                    continue
                if neighbor in seen:
                    continue
                
                p2 = points[neighbor]
                cost = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
                heapq.heappush(heap, (cost, neighbor))


        return total
