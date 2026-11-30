class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        n = len(triplets)
        targets = [False] * 3

        for triplet in triplets:
            if triplet[0] == target[0] and triplet[1] <= target[1] and triplet[2] <= target[2]:
                targets[0] = True
            
            if triplet[0] <= target[0] and triplet[1] == target[1] and triplet[2] <= target[2]:
                targets[1] = True
            
            if triplet[0] <= target[0] and triplet[1] <= target[1] and triplet[2] == target[2]:
                targets[2] = True

            if targets[0] and targets[1] and targets[2]:
                return True

        return False