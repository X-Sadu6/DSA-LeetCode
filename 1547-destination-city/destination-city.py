class Solution(object):
    def destCity(self, paths):
        """
        :type paths: List[List[str]]
        :rtype: str
        """
        n = len(paths)
        Y = []
        for i in range(n):
            Y.append(paths[i][0])
        for i in range(n):
            if paths[i][1] not in Y:
                return paths[i][1]     
        