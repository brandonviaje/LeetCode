class Solution:
    def reverseVowels(self, s: str) -> str:
        """
        given a Str we must reverse all the vowels in str

        we can use a hashmap to keep track of recently found vowels and index
        then another pass after to reverse all of em
        """

        vowels = {'a','e','i','o','u', 'A','E','I','O','U'}
        idx_vowel = {}  
        found_vowel = []
        idx = []
        result = ""

        for i in range(len(s)):
            if s[i] in vowels:
                found_vowel.append(s[i])
                idx_vowel[i] = s[i]

        # add idx where vowels are found
        for key,val in idx_vowel.items():
            idx.append(key)

        # build result str
        for i in range(len(s)):
            if idx and i == idx[0]:
                result += found_vowel.pop()
                del idx[0]
            else:
                result += s[i]
                
        return result