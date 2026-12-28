class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        """
        need to find an increasing subsequence.

        keep track of the smallest num and second smallest.

        if we find a num greater than curr smallest and second smallest, we found an increasing subsequence.
        even if we find a smaller first num, that still means our second num we were still able to find a smaller num so its still technically an increasing subsequence
        """

        num_1 = num_2 = float('inf')

        for n in nums:
            if n <= num_1:
                num_1 = n
            elif n <= num_2:
                num_2 = n
            else:
                return True

        return False