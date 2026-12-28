class Solution:
    def compress(self, chars: list[str]) -> int:
        index = 0
        i = 0

        while i < len(chars):
            j = i

            # traverse through str until we have diff char
            while(j < len(chars) and chars[j] == chars[i]):
                j += 1  

            # write curr chars[i]
            chars[index] = chars[i]
            index += 1  # update idx ptr

            # if more than 1 char, compress string
            if(j-i > 1):
                str_rep = str(j-i)
                chars[index:index+len(str_rep)] = list(str_rep) # overwrite arr with freq of chars[i]
                index += len(str_rep) # update idx ptr
            
            i = j # update ptr

        return index