class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        res = l = maxF = 0
        
        countChar = {}

        for r in range(len(s)):
            countChar[s[r]] = countChar.get(s[r], 0) + 1
            maxF = max(countChar[s[r]], maxF)

            while r - l + 1 - maxF > k:
                countChar[s[l]] -= 1
                l += 1
            
            #print(f"{s[l : r + 1]} accepted, length = {r - l + 1}")
            res = max(r - l + 1, res)
        
        return res