class Solution:
    def checkValidString(self, s: str) -> bool:
        lefts = []
        wilds = []

        for i, char in enumerate(s):
            if char == "(":
                lefts.append(i)

            elif char == ")":
                if lefts:
                    lefts.pop()
                elif wilds:
                    wilds.pop()
                else:
                    return False

            elif char == "*":
                wilds.append(i)

        # while len(wilds) > len(lefts):
        #     wilds.pop()
        
        print(char, lefts, wilds)

        while lefts and wilds :
            if wilds.pop() < lefts.pop():
                return False
        

        return len(lefts) == 0