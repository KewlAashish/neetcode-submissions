class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        """

        counter = {
            1: 1
            2: 2
            3: 2
            4: 2
            5: 2

        }

        start with 1: is groupsize == len([1]) ? No look for the next increasing one

        reduce the counter for the used numbers

        """

        hand.sort()

        freq = defaultdict(int)
        n = len(hand)

        for i in range(n):
            freq[hand[i]] = freq.get(hand[i], 0) + 1

        if n % groupSize != 0:
            return False

        groups_formed = 0

        for i in range(n):
            start = hand[i]

            if freq[start] <= 0:
                continue

            for card in range(start, start + groupSize):
                if card in freq and freq[card] > 0:
                    freq[card] -=1 
                else:
                    return False

        return True

