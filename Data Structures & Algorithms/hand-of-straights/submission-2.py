class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize > 0:
            return False

        def rm(val):
            rem[val] -= 1
            if rem[val] == 0:
                rem.pop(val)

        sets = n // groupSize
        rem = defaultdict(int)

        for card in hand:
            rem[card] += 1

        print(rem)

        for _ in range(sets):
            start = min(rem)
            rm(start)

            for i in range(1, groupSize):
                if start + i not in rem:
                    return False
                
                rm(start + i)
                    
        return True