class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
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