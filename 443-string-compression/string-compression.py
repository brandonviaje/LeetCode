class Solution:
    def compress(self, chars: list[str]) -> int:
        """
        compress str is <= curr char
        """

        index = 0
        i = 0

        while i < len(chars):
            j = i

            while j < len(chars) and chars[j] == chars[i]:
                j += 1

            chars[index] = chars[i]
            index += 1

            if(j-i > 1):
                str_rep = str(j-i)
                chars[index:index+len(str_rep)] = list(str_rep)
                index += len(str_rep)

            i = j

        return index