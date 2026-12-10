class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        e = len(tickets)
        tickets.sort()
        adjList = {start: deque() for start, end in tickets}

        for start, dest in tickets:
            adjList[start].append(dest)

        path = []

        def dfs(node):
            if node in adjList:
                while adjList[node]:
                    dest = adjList[node].popleft()
                    dfs(dest)

            path.append(node)

        dfs("JFK")
        path.reverse()
        return path

