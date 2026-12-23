class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:

        """
        [2,1,5,0,4,6] -> True
         ^
                 ^
                   ^

        [5,4,3,2,1] -> False

        brute force: try all possible combos O(n^3)

        approach: have two pointers going towards the center. we have an extra pointer to check for the final num
        if nums[l] < nums[r], we can search for a triplet that is nums[l]<=nums[mid]<=nums[r].
        if its not, how can we traverse the array? we can either move left inwards or right ptr inwards. we can do a recursive implementation to explore both. we will need a base case tho

         def check(l,r):
            while l < r:
                if nums[l] < nums[r]:
                    mid = l + 1

                    while mid < r:

                        if nums[l] < nums[mid] < nums[r]:
                            return True
                      
                        mid += 1
                else:
                    return check(l+1,r) or check(l,r-1)

            return False

        return check(0,len(nums)-1)


        optimal: keep track of the running smallest and second smallest num.
        - keep updating as we go through loop since if we find a smaller one later on, you can safely say there exists an increasing triplet subsequence as soon as u see a number bigger than the last updated first num and second num. even though that last updated first num is not one of the actual numbers of the increasing triplet subsequence
        """
        
        smallest = second_smallest = float('inf')

        for n in nums:
            # update smallest and second smallest
            if n <= smallest:
                smallest = n
            elif n <= second_smallest:
                second_smallest = n
            else: # that means n > smallest and second smallest
                return True

        # we couldnt find an increasing subseq
        return False

