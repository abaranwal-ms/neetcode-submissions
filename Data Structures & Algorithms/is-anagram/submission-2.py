class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        d1 = {}
        d2 = {}

        if len(s)!=len(t):
            return False
        
        for i in range(0, len(s)):
            if s[i] not in d1:
                d1[s[i]] = 1
            else:
                d1[s[i]] += 1

            if t[i] not in d2:
                d2[t[i]] = 1
            else:
                d2[t[i]] += 1    

        if len(d1) != len(d2):
            return False
        
        for k,v in d1.items():
            if k not in d2 or d2[k] != v:
                return False

        return True
        
        '''
        cnt1 = [0] * 26
        cnt2 = [0] * 26

        if len(s)!=len(t):
            return False
        
        for i in range(0, len(s)):
            #get int representation
            c1 = ord(s[i]) - ord('a')
            c2 = ord(t[i]) - ord('a')

            cnt1[c1] += 1
            cnt2[c2] += 1
        
        for i in range(0, 26):
            if cnt1[i] != cnt2[i]:
                return False
        return True

        '''