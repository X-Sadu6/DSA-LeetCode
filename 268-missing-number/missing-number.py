class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)+1
        X = [Num for Num in range(n)]
        for num in X:
            if num not in nums:
                return num
            
        