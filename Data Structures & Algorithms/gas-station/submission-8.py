class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        combo = []
        start = 0 
        streak = 0
        total = 0

        for i in range(n):
            combo.append(gas[i] - cost[i])
            total += combo[i]

            streak += combo[i]
            if streak < 0:
                start = i + 1
                streak = 0
            
        if total < 0:
            return -1

        return -1 if total < 0 else start