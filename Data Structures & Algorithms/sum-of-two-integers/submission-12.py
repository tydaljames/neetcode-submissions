class Solution:
    def getSum(self, a: int, b: int) -> int:
        if a == 0:
            return b
        if b == 0:
            return a

        print = lambda *args, **kwargs: None

        carry = 0
        c = 0
        power = 0
        mask = 1
        neg = False

        print(f"{a:b}")

        if (a < 0 and b < 0) or (a > 0 and b > 0):
            if a < 0:
                neg = True
                a *= -1
                b *= -1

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
            if neg:
                c *= -1

        elif a < 0 or b < 0:
            print("neg time")
            if abs(b) > abs(a):
                a, b = b, a

            if a < 0:
                a *= -1
                neg = True
            if b < 0:
                b *= -1

            while mask <= a or mask <= b:
                if (mask & a) == mask and (mask & b) == mask:
                    if carry:
                        c |= mask

                elif (mask & a) == mask and (mask & b) != mask:
                    if carry:
                        carry = 0
                    else:
                        c |= mask

                elif (mask & a) != mask and (mask & b) == mask:
                    if not carry:
                        c |= mask
                        carry = 1

                else:
                    if carry:
                        c |= mask
                
                power += 1
                mask = pow(2, power)

            # if carry:
            #     c |= mask
            if neg:
                c *= -1

        return c

            
