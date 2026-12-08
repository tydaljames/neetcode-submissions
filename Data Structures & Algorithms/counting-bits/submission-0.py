class Solution:
    def countBits(self, n: int) -> List[int]:
        counts = []

        for num in range(n + 1):
            count = 0

            while num > 0:
                num &= (num - 1)
                count += 1

            counts.append(count)

        return counts