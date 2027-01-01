class Solution:
    def countPrefixes(self, words: list[str], s: str) -> int:
        """
        iterate through each words, get the curr len of word. compare by slicing beginning of s up to the curr word len
        if the prefix matches the curr word, increment the result
        """
        
        result = 0

        for word in words:
            curr_len = len(word)

            if word == s[:curr_len]:
                result += 1

        return result
