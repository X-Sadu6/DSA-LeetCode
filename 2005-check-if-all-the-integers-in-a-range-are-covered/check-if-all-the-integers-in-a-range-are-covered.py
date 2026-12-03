class Solution(object):
    def isCovered(self, ranges, left, right):
        """
        :type ranges: List[List[int]]
        :type left: int
        :type right: int
        :rtype: bool
        """
        X = [num for num in range(left,right+1)]
        Z = []
        for i in range(len(ranges)):
            Z.extend(range(ranges[i][0],ranges[i][1]+1))
        if set(Z)>=set(X):
            return True
        else:
            return False

        
                