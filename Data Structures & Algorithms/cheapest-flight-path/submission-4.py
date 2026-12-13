class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adjList = [[] for _ in range(n)]

        for start, end, price in flights:
            adjList[start].append((price, end))

        # print(adjList)


        heap = [(0, src, -1)]
        numHops = [float('inf')] * n


        while heap:
            price1, node, hops = heapq.heappop(heap)

            if node == dst:
                return price1
            if hops == k or hops > numHops[node]:
                continue

            numHops[node] = hops
            
            for price2, neighbor in adjList[node]:
                heapq.heappush(heap, (price1 + price2, neighbor, hops + 1))


        return -1