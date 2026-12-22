class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        """
        we are given strs, and we have to merge both into one str
        alternate each char, and if one str is longer add the remaining


        approach: use ptrs to alternate characters in both strings, build our result str
        if one index is out of bounds, fill in the rest

        abc
           ^
        pqr
           ^

        apbqcr
        """

        ptr1,ptr2 = 0,0
        result = ""

        while ptr1 < len(word1) and ptr2 < len(word2):
            result += word1[ptr1]
            ptr1 += 1

            result += word2[ptr2]
            ptr2 += 1

        # fill in leftover chars
        while ptr1 < len(word1):
            result += word1[ptr1]
            ptr1 += 1


        while ptr2 < len(word2):
            result += word2[ptr2]
            ptr2 += 1


        return result