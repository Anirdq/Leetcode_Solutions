class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        result = []
        q = max(candies)

        for i in range(len(candies)):
            if candies[i]+extraCandies >= q:
                result.append(True)
            if candies[i]+extraCandies <q:
                result.append(False)
        return result                
           

        