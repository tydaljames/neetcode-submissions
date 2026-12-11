class Solution:
    def hammingWeight(self, n: int) -> int:
        total = 0
        while n > 0:
            print(f"{n:b}")
            n &= (n - 1)
            print(f"{n:b}")
            n >>= 1
            print(f"{n:b}")
            total += 1

        return total