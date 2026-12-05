class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        Y = []
        X = list(set(arr))
        for i in range(len(X)):
            count = 0
            for j in range(len(arr)):
                if X[i] == arr[j]:
                    count+=1
            Y.append(count)
        for i in Y:
            if Y.count(i)>=2:
                return False
        else:
            return True
        
            

            



        
        