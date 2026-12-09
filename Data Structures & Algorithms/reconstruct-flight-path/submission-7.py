class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        n = len(tickets)
        allNodes = set()
        idx = 0

        adjList = []
        mappings = {}

        for u, v in tickets:
            if u not in mappings:
                mappings[u] = idx
                adjList.append([])
                idx += 1

            adjList[mappings[u]].append(v)


        for i in range(len(adjList)):
            adjList[i] = deque(sorted(adjList[i]))
        
        path = []

        def dfs(node):
            # if len(path) == len(tickets) + 1:
            #     return True

            # seen = set()

            while node in mappings and adjList[mappings[node]]:
                neighbor = adjList[mappings[node]].popleft()
                # path.append(neighbor)

                if dfs(neighbor):
                    return True

                # path.pop()
                # adjList[mappings[node]].append(neighbor)

                # if neighbor in seen:
                #     return False

                # seen.add(neighbor)


            path.append(node)
            return False

        dfs("JFK")
        path.reverse()
        return (path)