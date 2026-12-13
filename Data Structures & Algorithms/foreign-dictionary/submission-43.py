class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)

        if n == 1:
            return words[0]

        order = {char: set() for word in words for char in word}

        for i in range(n - 1):
            word1 = words[i]
            word2 = words[i + 1]

            minLen = min(len(word1), len(word2))

            if len(word1) > len(word2) and word1[:minLen] == word2[:minLen]:
                return ""

            for k in range(minLen):
                char1 = word1[k]
                char2 = word2[k]

                if char1 != char2:
                    order[char1].add(char2)

                    # seen.add(char1)
                    # seen.add(char2)

                    # while k < max(len(word1), len(word2)):
                    #     if k < len(word1):
                    #         seen.add(word1[k])
                    #     if k < len(word2):
                    #         seen.add(word2[k])

                    #     k += 1

                    break
                # else:
                #     seen.add(char1)
        

        # numNodes = len(seen)
        # seen = ()

        seen = {}

        def dfs(node):
            if node in seen:
                return seen[node]

            # if node not in seen:
            #     if node in path:
            #         return True
            #     return False

            # if node in seen:
            #     seen.remove(node)

            seen[node] = True

            if node in order:

                for neighbor in order[node]:
                    if dfs(neighbor):
                        return True


            seen[node] = False
            path.append(node)
            return False

        path = []

        for node in order:
            if node not in order.values() and dfs(node):
                return ""

        # seencopy = seen.copy()
        # for node in seencopy:
        #     if set(node) not in order.values():
        #         if not dfs(node):
        #             return ""

        path.reverse()

        return "".join(path)
                    

