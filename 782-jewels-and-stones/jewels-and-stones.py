class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        Jewels_L = list(jewels)
        Stones_L = list(stones)
        count = 0
        for i in Stones_L:
            if i in Jewels_L and i in Stones_L:
                count+=1
        return count

        