class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        X =  []
        Y = []
        for i in range(len(nums1)):
            if nums1[i] in nums1 and nums1[i] not in nums2:
                X.append(nums1[i])
        for i in range(len(nums2)):
            if nums2[i] in nums2 and nums2[i] not in nums1:
                Y.append(nums2[i])
        Z = [list(set(X)),list(set(Y))]
        return Z


        