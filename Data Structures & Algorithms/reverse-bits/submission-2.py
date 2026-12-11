class Solution:
    def reverseBits(self, n: int) -> int:
        newBits = 0

        for _ in range(32):
            x = (n & 1)
            newBits <<= 1
            newBits += x
            n >>= 1

            # print(f"{n:b}", f"{newBits:b}")

        return newBits