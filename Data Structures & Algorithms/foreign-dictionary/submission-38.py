class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)

        if n == 1:
            return words[0]

        order = {char: set() for word in words for char in word}
        seen = set()

        for i in range(n - 1):
            word1 = words[i]
            word2 = words[i + 1]

            minLen = min(len(word1), len(word2))

            # if 

            # match = False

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
        

        numNodes = len(seen)

        def dfs(node):
            if node not in seen:
                if node in path:
                    return True
                return False

            if node in seen:
                seen.remove(node)

            if node in order:

                for neighbor in order[node]:
                    if not dfs(neighbor):
                        return False

            path.append(node)
            return True

        path = []

        seencopy = seen.copy()
        for node in seencopy:
            if set(node) not in order.values():
                if not dfs(node):
                    return ""

        path.reverse()

        return "".join(path) if len(path) == len(seencopy) else ""
                    

