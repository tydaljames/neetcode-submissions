class Solution:
    def reverseBits(self, n: int) -> int:
        newBits = 0
        i = 31

        while n > 0:
            bit = (n & 1)
            n >>= 1

            newBits |= bit << i
            i -= 1
            # newBits += x

        return newBits
