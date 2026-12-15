class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        m = len(num1)
        n = len(num2)

        prod = 0

        for i in range(m):
            digit1 = (ord(num1[i]) - 48) * pow(10, (m - 1) - i)
            for j in range(n):
                digit2 = (ord(num2[j]) - 48) * pow(10, (n - 1) - j)

                prod += digit1 * digit2

                # print(digit1, digit2, prod)


        return str(prod)
