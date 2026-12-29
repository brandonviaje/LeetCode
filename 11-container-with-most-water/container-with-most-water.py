class Solution:
    def maxArea(self, height: list[int]) -> int:
        l,r = 0,len(height)-1
        result = float('-inf')
        while l < r:   
            min_height = min(height[l],height[r])

            result = max(result, min_height * (r-l))

            # update ptrs
            if height[l] > height[r]:
                r -= 1
            else:
                l += 1
            
        return result