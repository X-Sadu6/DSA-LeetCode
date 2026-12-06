class Solution(object):
    def distributeCandies(self, candyType):
        """
        :type candyType: List[int]
        :rtype: int
        """
        X = list(set(candyType))
        x = len(X)
        R = len(candyType)
        r = R/2
        if x>=r:
            return r
        else:
            return x
        
        
                