class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left,right = 0,0
        zeros,result = 0,0

        while right < len(nums):
            # expand
            if nums[right] == 0:
                zeros += 1

            right += 1

            # shrink
            while left < right and zeros > 1:
                if nums[left] == 0:
                    zeros -= 1

                left += 1

            # capture result
            result = max(result,right - left)

        return result-1