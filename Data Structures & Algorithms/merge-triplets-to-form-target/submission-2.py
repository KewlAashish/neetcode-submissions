class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # triplets.sort()

        place_to_fill = 0
        n = len(triplets)

        result = [0, 0, 0]

        for i in range(n):
            # merge only if the elements in the triplet are not greater that the target
            not_valid = False
            curr = triplets[i]

            for j in range(3):
                if target[j] < curr[j]:
                    not_valid = True

            if not_valid:
                continue

            for j in range(3):
                result[j] = max(result[j], curr[j])

        return result == target