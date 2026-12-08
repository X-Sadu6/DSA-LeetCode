class Solution(object):
    def sumOfUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count=0
        X =set()
        for i in range(len(nums)):
            if nums.count(nums[i])==1:
                count+=nums[i]
        return count
        