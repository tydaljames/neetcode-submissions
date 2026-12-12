class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)

        if n == 1:
            return words[0]

        order = {}
        seen = set()

        for i in range(n - 1):
            word1 = words[i]
            # for j in range(i + 1, n):
            word2 = words[i + 1]

            match = False

            for k in range(max(len(word1), len(word2))):
                if k == len(word2):
                    return ""

                char2 = word2[k]

                if k >= len(word1):
                    seen.add(char2)
                    continue

                char1 = word1[k]
                if char1 != char2:
                    seen.add(char1)
                    seen.add(char2)

                    if char1 not in order:
                        order[char1] = set()
                    order[char1].add(char2)

                    while k < max(len(word1), len(word2)):
                        if k < len(word1):
                            seen.add(word1[k])
                        if k < len(word2):
                            seen.add(word2[k])

                        k += 1

                    break
                else:
                    seen.add(char1)
        

        for node in order:
            print(node, order[node])


        numNodes = len(seen)

        print(seen, numNodes)


        def dfs(node):
            if node not in seen:
                if node in path:
                    return True
                return False

            if node in seen:
                seen.remove(node)

            if node in order:

                for neighbor in order[node]:
                    # dfs(neighbor)
                    if not dfs(neighbor):
                        return False

            path.append(node)

            # if len(seen) == 0:
            return True

        path = []

        print("uWu", seen, order.values())

        res = False
        seencopy = seen.copy()
        for node in seencopy:
            print("~ ", node)

            if set(node) not in order.values():
                print("***", node)

                
                res = dfs(node)
                # break

        print(path, len(path), seen, len(seen), res, order)

        # for node in seen:
        #     path.append(node)
        path.reverse()

        return "".join(path) if len(path) == len(seencopy) else ""
                    

