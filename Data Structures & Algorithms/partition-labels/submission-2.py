class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        n = len(s)
        substrings = []
        latest = [-1] * 26

        for i, char in enumerate(s):
            latest[ord(char) - ord('a')] = i

        left = 0
        size = 0
        right = 0

        for left, char in enumerate(s):
            size += 1
            right = max(latest[ord(char) - ord('a')], right)

            if left == right:
                substrings.append(size)
                size = 0



      


        return substrings