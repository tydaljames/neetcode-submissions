class Solution:
    def myPow(self, x: float, n: int) -> float:
        res = x
        # if x == 0 or x == 1:
        #     return x
        # if x == -1:
        #     return 1 if n % 2 == 0 else -1
        # if x == 2 and n >= 0:
        #     return int(x) << (n - 1)
        # if x == -2 and n >= 0:
        #     x = int(x) << (n - 1)
        #     return x if n % 2 == 1 else x * -1

        # def calc(x, n):
        #     if n == 0:
        #         return 1
        #     if n == 1:
        #         return x

        #     val = calc(x, n // 2)
        #     return val * val * calc(x, n % 2)

        def calc(x, n):
            print(x, n)
            if n == 0:
                return 1
            if n == 1:
                return x
            if n == -1:
                return 1 / x

            val = calc(x, n // 2)
            print(val)
            return val * val * calc(x, n % 2)

        print(-5 % -2)

        return calc(x, n)


            

        

        return x