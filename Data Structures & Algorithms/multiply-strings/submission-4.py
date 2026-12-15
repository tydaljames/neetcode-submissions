class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        m = len(num1)
        n = len(num2)

        if n > m:
            return self.multiply(num2, num1)

        prod = 0

        int1 = 0

        for i in range(m):
            int1 += (ord(num1[i]) - 48) * pow(10, (m - 1) - i)

        print(int1)

        for j in range(n):
            digit2 = (ord(num2[j]) - 48) * pow(10, (n - 1) - j)

            prod += int1 * digit2


        return str(prod)
