class Solution:
    def reverse(self, x: int) -> int:
        maxInt = pow(2, 31) - 1
        minInt = pow(2, 31) * -1

        rev = 0

        neg = False
        if x < 0:
            neg = True
            x *= -1

        while x != 0:
            rev *= 10
            rev += (x % 10)
            print(x, rev)

            x //= 10

        if neg:
            rev *= -1

        return rev if rev < maxInt and rev > minInt else 0

