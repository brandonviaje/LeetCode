class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s2) < len(s1):
            return False

        # make static window
        l,r = 0,0

        while r < len(s1):
            r += 1

        while r < len(s2):
            # check if theres permutation in s2
            if Counter(s1) == Counter(s2[l:r]):
                return True

            # slide window
            l += 1
            r += 1

        return Counter(s1) == Counter(s2[l:r])