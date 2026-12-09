class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adjList = {start: deque() for start, end in tickets}
        tickets.sort(reverse=True)

        for u, v in tickets:
            adjList[u].append(v)

        path = []

        def dfs(node):
            while node in adjList and adjList[node]:
                neighbor = adjList[node].pop()
                dfs(neighbor)

            path.append(node)

        dfs("JFK")
        path.reverse()
        return path