class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        
        """
        we have to check if we can add n new flowers to the flowerbed already.

        if we can't return false, if we can return true

        once we encounter an empty bed, check l + r to see if both empty also

        if n == 0, true else false
        """
        i = 0
        count = 0

        while i < len(flowerbed):
            # empty bed
            if flowerbed[i] == 0:
                #  check if l + r is empty
                empty_left = i==0 or flowerbed[i-1] == 0
                empty_right = i==len(flowerbed)-1 or flowerbed[i+1] == 0

                if empty_left and empty_right:
                    flowerbed[i] = 1
                    count += 1

                    if count >= n:
                        return True

            i += 1

        return count >= n