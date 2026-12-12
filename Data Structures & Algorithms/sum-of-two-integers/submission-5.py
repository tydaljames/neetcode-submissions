class Solution:
    def getSum(self, a: int, b: int) -> int:
        if a < 0 or b < 0:
            return a + b

        carry = 0
        c = 0
        power = 0
        mask = 1

        print(f"{a:b}")

        while mask <= a or mask <= b:
            if (mask & a) == mask and (mask & b) == mask:
                if carry:
                    c |= mask
                else:
                    carry = 1

            elif (mask & a) == mask or (mask & b) == mask:
                if not carry:
                    c |= mask
            
            else:
                if carry:
                    c |= mask
                    carry = 0
            
            power += 1
            mask = pow(2, power)

        if carry:
            c |= mask
        return c

            
