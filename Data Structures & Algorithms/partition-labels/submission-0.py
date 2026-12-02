class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        """
        x y x x y z b z b b i s l
        x: [0, 2, 3]
        y: [1, 4]
        z: [5, 7]
        b: [6, 8, 9]
        i: [10]
        s: [11]
        l: [12]

        left = 0
        possible_end = 3
        encounter a new char
        """

        n = len(s)

        freq = defaultdict(list)

        for i in range(n):
            ch = s[i]
            freq[ch].append(i)

        left = 0
        right = 0
        possible_end = -1
        
        curr_freq = {}

        result = []

        while right < n + 1:
            if right == n:
                if left != right:
                    result.append(right - left)
                
                return result

            ch = s[right]

            curr_freq[ch] = True
            ch_end = freq[ch][-1]
            possible_end = max(ch_end, possible_end)

            if right == possible_end:
                result.append(right - left + 1)
                left = right + 1
                curr_freq = {}

            right += 1

        return result

