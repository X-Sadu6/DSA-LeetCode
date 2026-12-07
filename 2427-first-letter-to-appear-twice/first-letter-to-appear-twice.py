class Solution(object):
    def repeatedCharacter(self, s):
        """
        :type s: str
        :rtyp
        """
        Y = list(set(s))
        n = len(Y)
        X = set()
        for i in range(len(s)):
            if s[i] in X:
                return s[i]
            else:
                X.add(s[i])

                        


            


        