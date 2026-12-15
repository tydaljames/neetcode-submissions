class Solution:
    def myPow(self, x: float, n: int) -> float:
        def calc(x, n):
            print(x, n)
            if n == 1:
                return x
            if n == -1:
                return 1 / x
            if x == 2 and n >= 0:
                return int(x) << (n - 1)
            if x == -2 and n >= 0:
                x = int(x) << (n - 1)
                return x if n % 2 == 1 else x * -1

            val = 1 if n // 2 == 0 else calc(x, n // 2)
            rem = 1 if n % 2 == 0 else calc(x, n % 2)
            return val * val * rem


        return calc(x, n)


            

        

        return x