class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #lcs[i] = lcs[i-1] + 1, if no repeat, lastInd[c] < i - lcs[i-1]
        #else: new lcs ending at i is just after the repeat of c=charAt[i] occurred, which is lastInd[c] to i = i-lastInd[c] + 1
        if not s or len(s) < 1:
            return 0

        lastInd = {}
        lcs = [1]
        lastInd[s[0]] = 0
        maxLcs = 1 #ending at index 0

        for i in range(1, len(s)):
            c = s[i]
            currLcs = -1    
            if c not in lastInd or lastInd[c] < i - lcs[i-1]:
                currLcs = lcs[i-1] + 1
            else:
                currLcs = i - lastInd[c]
            lastInd[c] = i
            lcs.append(currLcs)
            maxLcs = max(currLcs, maxLcs)
        return maxLcs
        