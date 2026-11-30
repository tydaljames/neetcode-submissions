class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        n = len(triplets)
        candidates = [set(), set(), set()]

        for i in range(n):
            triplet = triplets[i]

            # 1st
            if triplet[0] == target[0]:
                candidates[0].add(i)

            # 2nd
            if triplet[1] == target[1]:
                candidates[1].add(i)

            # 3rd
            if triplet[2] == target[2]:
                candidates[2].add(i)

        print(candidates)

        tf = False

        for i in candidates[0]:
            cand0 = triplets[i]
            for j in candidates[1]:
                cand1 = triplets[j]

                # print(cand0, cand1)
                if cand1[0] > cand0[0] or cand0[1] > cand1[1] or cand0[2] > target[2] or cand1[2] > target[2]:
                    continue

                triplets[j] = [cand0[0], cand1[1], max(cand0[2], cand1[2])]
                cand1 = triplets[j]
                # print(cand1)

                for k in candidates[2]:
                    cand2 = triplets[k]

                    if cand2[0] > cand1[0] or cand2[1] > cand1[1] or cand1[2] > cand2[2]:
                        continue

                    return True

        # print(candidates)



        return False