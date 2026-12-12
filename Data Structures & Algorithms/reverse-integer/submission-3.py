class Solution:
    def reverse(self, x: int) -> int:
        maxInt = pow(2, 31) - 1
        minInt = pow(2, 31) * -1

        print(f"{x:b}")

        rev = 0

        neg = False
        if x < 0:
            neg = True
            x *= -1

        while x != 0:
            if rev > maxInt / 10:
                return 0
            rev *= 10
            rev += (x % 10)
            x //= 10

        if neg:
            rev *= -1

        print(f"{rev:b}")


        return rev if rev < maxInt and rev > minInt else 0

