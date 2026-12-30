'''
You are given two strings s1 and s2.

Return true if s2 contains a permutation of s1, or false otherwise. That means if a permutation of s1 exists as a substring of s2, then return true.

Both strings only contain lowercase letters.
'''

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #from s1, create a freq map of each char
        #iterate over s2, st l = i.. r = i+ len(s1)-1 is a window to validate
        # if newChar introduced is not in freq
        # this substring should be discarded and move l to r + 1
        # reduce newChar reduces freq to < 0
        # increment l.. till you hit the newChar
        # once hit the newChar, l is now l += 1. r has to cover elements till it encounters again broken condition
        # this looks more on sliding on l and r is just validating if l..r make sense

        freq = {}
        charSet = set(s1)
        debug = False
        
        for c in s1:
            freq[c] = freq.get(c, 0) + 1
        r = l = 0
        
        while l <= r and r < len(s2):
            c = s2[r]
            if c not in charSet:
                #first unset all freq
                for i in range(l, r):
                    freq[s2[i]] += 1
                r = l = r + 1
                continue
            # c is s1, if its already crossed
            # shrink l till we upsert freq[c] to 1
            if freq[c] == 0:
                while l <= r:
                    #l being skipped
                    freq[s2[l]] += 1
                    l += 1
                    if s2[l-1] == c:
                        break
                #at this point s2[l] = c
                #l..r is current window
            freq[c] -= 1
            if debug: print(f"a window { s2[l : r + 1]} exp len : {len(s1)}, cur len {r - l + 1}")

            #check if l..r is of len (s1)
            if r - l + 1 == len(s1):
                return True
            r += 1
        
        return False

