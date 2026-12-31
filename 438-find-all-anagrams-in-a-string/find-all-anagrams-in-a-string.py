class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        """
        make a sliding window of size p
        if Counter for curr window matches p Counter, add l ptr then increment
        """

        result = []

        p_count = Counter(p)
        s_count = Counter(s[:len(p)])

        l = 0

        for r in range(len(p),len(s)):
            
            # check if anagram of curr window
            if p_count == s_count:
                result.append(l)

            # shift window
            s_count[s[l]] -= 1
            s_count[s[r]] += 1

            if s_count[s[l]] == 0:
                del s_count[s[l]]

            l += 1

        # check for last index 
        if p_count == s_count:
                result.append(l)

        return result