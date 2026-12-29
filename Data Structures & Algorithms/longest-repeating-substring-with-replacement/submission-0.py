class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        allChars = set(s)

        res = 0

        for c in allChars:
            countC = l = 0
            for r in range(len(s)):
                if s[r] == c:
                   countC += 1

                #if l, r and repeated c need more than k replacements 
                # then window by l, r need to be shrunk from left. 

                while (r - l + 1 - countC) > k:
                    if s[l] == c:
                        countC -= 1
                    l += 1
                
                #r, l is the window size for this c

                res = max(r -l + 1, res)
        
        return res