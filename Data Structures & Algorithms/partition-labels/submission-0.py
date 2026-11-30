class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        n = len(s)
        substrings = []
        latest = [-1] * 26

        for i, char in enumerate(s):
            latest[ord(char) - ord('a')] = i

        # print(latest)

        left = 0
        right = left + 1

        while left < n:
            start = left
            char = s[left]
            right = latest[ord(char) - ord('a')]
            left += 1

            while left <= right:
                char = s[left]
                right = max(latest[ord(char) - ord('a')], right)

                left += 1

            substrings.append((right - start) + 1)


        return substrings