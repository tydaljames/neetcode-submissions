class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adjList = {start: deque() for start, end in tickets}
        tickets.sort()

        for start, end in tickets:
            adjList[start].append(end)

        path = []

        def dfs(node):
            while node in adjList and adjList[node]:
                neighbor = adjList[node].popleft()
                dfs(neighbor)

            path.append(node)


        dfs("JFK")

        return path[::-1]