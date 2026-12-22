class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        """
        basically have to check for each kid if we give them extraCandies, if they will have
        the most out of the curr kids already, if it is greater than it, then true

        track the max amt of candy each kid has already. then we iterate again to check if we add extraCandies, it will surpass the max amt
        """

        max_candy = float('-inf')
        result = []

        # track max candies
        for candy in candies:
            if max_candy < candy:
                max_candy = candy

        # iterate thru arr
        for i in range(len(candies)):
            # if kid was given all extraCandies and surpasses max tracked then set true
            if candies[i] + extraCandies >= max_candy:
                result.append(True)
            else:
                result.append(False)

        return result