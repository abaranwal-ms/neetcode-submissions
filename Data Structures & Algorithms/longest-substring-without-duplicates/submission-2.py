class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s or len(s) < 0: return 0
        l, r = 0, 1
        st = set(s[0])
        maxWindowSoFar = 1 #l..r-1

        while(r<len(s)):
            #qu is can r be included in window
            c = s[r]
            #if c in st:
                #shrink window by moving l till position, c is not repeated
            while c in st:
                #remove s[l] from st
                st.remove(s[l])
                l += 1
            st.add(c)
            #new window = l..r
            maxWindowSoFar = max(r - l + 1, maxWindowSoFar)
            r += 1
        return maxWindowSoFar