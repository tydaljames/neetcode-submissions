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
                    if char1 not in order:
                        order[char1] = set()
                    if char2 not in order:
                        order[char2] = set()

                    order[char1].add(char2)
                    break
               
        

        # numNodes = len(seen)
        # seen = ()

        seen = {}

        def dfs(node):
            if node in seen:
                return seen[node]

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
            if dfs(node):
                return ""

        path.reverse()

        return "".join(path)
                    

