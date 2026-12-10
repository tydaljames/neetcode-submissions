class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = [[] for _ in range(n + 1)]

        for start, end, time in times:
            adjList[start].append((time, end))

        heap = [(0, k)]
        total = 0
        seen = set()

        while heap:
            w1, node = heapq.heappop(heap)

            if node in seen:
                continue

            seen.add(node)
            total = w1

            for w2, neighbor in adjList[node]:
                if neighbor in seen:
                    continue

                heapq.heappush(heap, (w1 + w2, neighbor))

        return total if len(seen) == n else -1
