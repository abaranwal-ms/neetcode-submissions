class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        debug  = False

        minSoFar = len(s) + 1
        minInd = -1

        l = 0
        r = 0

        freqTarget = {}
        freqWindow = {}


        for c in t:
            freqTarget[c] = freqTarget.get(c, 0) + 1

        if len(t) == 1 and s[0] == t[0]:
            return t

        if len(t) > len(s):
            return ""

        satisfiesCount = 0
        uniqueCharCount = len(freqTarget.keys())

        while l <= r and r < len(s):
            #we need to add r to list
            #but if r - l + 1 > = minSoFar
            
            if debug: print(f"checking for {s[l:r+1]}")

            while l < r and ((r - l + 1 >= minSoFar) or freqTarget.get(s[l], 0) < freqWindow[s[l]]) :
                if debug: print(f"time to go {s[l]}")    
                
                prevInWindow = freqWindow[s[l]] 
                currentlyInWindow = freqWindow[s[l]] = prevInWindow - 1

                neededInTarget = freqTarget.get(s[l], 0)

                if neededInTarget == prevInWindow:
                    #means a flip happened and this count is no longer sufficient
                    satisfiesCount -= 1
                
                l += 1 #l is increased to shrink
                

            if debug: print(f"curtailed {s[l:r+1]}")

            prevInWindow = freqWindow.get(s[r], 0)
            # add effect of adding r
            currentlyInWindow = freqWindow[s[r]] = 1 + prevInWindow
            
            neededInTarget = freqTarget.get(s[r], 0)
            if neededInTarget == currentlyInWindow:
                    #means a flip happened and this count is sufficient now
                    satisfiesCount += 1
            
            #now check if l..r make a valid
            '''
            containsT = True
            for c, count in freqTarget.items():
                if freqWindow.get(c, 0) < count:
                    containsT = False
                    break
            '''

            containsT = satisfiesCount == uniqueCharCount

            if debug: print(f" validating substr {s[l:r+1]} and minSoFar={minSoFar} and contains={containsT}")

            if containsT:
                curLen = r - l + 1
                if curLen < minSoFar:
                    minSoFar = curLen
                    minInd = l

            r += 1

        if minInd == -1:
            return ""

        return s[minInd : minInd + minSoFar]
