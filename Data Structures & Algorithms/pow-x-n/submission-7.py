class Solution:
    def myPow(self, x: float, n: int) -> float:
        res = 1
        if x == 0 or x == 1:
            return x
        if x == -1:
            return 1 if n % 2 == 0 else -1
        if x == 2 and n >= 0:
            return int(x) << (n - 1)
        if x == -2 and n >= 0:
            x = int(x) << (n - 1)
            return x if n % 2 == 1 else x * -1

        if n < 0:
            while n != 0 and res != 0:
                res /= x
                n += 1
        else:
            for _ in range(n):
                res *= x

        return res