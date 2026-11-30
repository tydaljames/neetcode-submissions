class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        n = len(triplets)
        targets = set()

        for triplet in triplets:
            if triplet[0] > target[0] or triplet[1] > target[1] or triplet[2] > target[2]:
                continue

            for i, val in enumerate(triplet):
                if val == target[i]:
                    targets.add(i)

                if len(targets) == 3:
                    return True

        # return targets[0] and targets[1] and targets[2]
        return False