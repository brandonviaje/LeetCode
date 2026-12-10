class Solution:
    def findBuildings(self, heights: list[int]) -> list[int]:
        """
        buildings only have a view if all buildings to right are shorter

        [4,2,3,1]
         ^
         has a view larger than all the other buildings

        [6,2,4,5,7,2]
        result = [4,5] buildings 4 and 5 can see ocean

        brute force: check if each building has a greater height, add to result if true

        thinking of a monotonic stack to keep track of buildings shorter, because everything has to be strictly smaller
        if the element in the stack passes all checks and still remains in the thing, then add it to the result

        [4,2,3,1]

        [0]

        """

        stack = []

        for i in range(len(heights)):
            # remove building from stack if smaller than building next to it
            while stack and heights[i] >= heights[stack[-1]]:
                stack.pop()

            stack.append(i)

        return stack