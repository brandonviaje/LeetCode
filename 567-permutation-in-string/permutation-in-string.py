class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s2) < len(s1):
            return False

        # build initial freq map once
        s1_count = Counter(s1)
        window_count = Counter(s2[:len(s1)])

        if s1_count == window_count:
            return True

        l = 0

        # slide window one char at a time 
        for r in range(len(s1), len(s2)):
            
            window_count[s2[r]] += 1 # add new char on right
            window_count[s2[l]] -= 1 # remove old char on left

            # clean up zero counts so comparison is accurate
            if window_count[s2[l]] == 0:
                del window_count[s2[l]] 
                
            l += 1

            if s1_count == window_count:
                return True

        return False
