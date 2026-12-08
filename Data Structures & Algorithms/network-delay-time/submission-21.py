class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = [[] for _ in range(n + 1)]

        for u, v, t in times:
            adjList[u].append((v, t))

        heap = [(0, k)]
        seen = set()
        maxTime = 0

        while heap:
            weight1, node1 = heapq.heappop(heap)

            if node1 in seen:
                continue
            seen.add(node1)
            maxTime = max(weight1, maxTime)
            if len(seen) == n:
                return weight1

            for node2, weight2 in adjList[node1]:
                if node2 in seen:
                    continue
                
                heapq.heappush(heap, (weight2 + weight1, node2))

        return -1