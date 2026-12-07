class Solution(object):
    def halvesAreAlike(self, s):
        """
        :type s: str
        :rtype: bool
        """
        K = list(s)
        X = s[:(len(K)/2)]
        Y = s[(len(K)/2):]
        Z = ['a', 'e', 'i','o', 'u', 'A', 'E', 'I', 'O', 'U']
        cnt = 0
        Cnt = 0
        for i in X:
            if i=='a' or i=='e' or i=='i' or i=='o' or i=='u' or i=='A' or i=='E' or i=='I' or i=='O' or i=='U':
                cnt+=1
        for i in Y:
            if i=='a' or i=='e' or i=='i' or i=='o' or i=='u' or i=='A' or i=='E' or i=='I' or i=='O' or i=='U':
                Cnt+=1
        if cnt==Cnt:
            return True
        else:
            return False

