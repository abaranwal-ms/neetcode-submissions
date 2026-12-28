class Solution:
    def isPalindrome(self, s: str) -> bool:
        stIn = 0
        lastIn = len(s) - 1

        s = s.lower()

        #loop to clean
        
        while stIn <= lastIn:

            while stIn < len(s) and not self.isValid(s[stIn]): stIn += 1
            while lastIn >= 0 and not self.isValid(s[lastIn]): lastIn -= 1

            if stIn > lastIn:
                break

            if s[stIn] != s[lastIn]:
                return False

            stIn += 1
            lastIn -= 1
        
        return True

    def isValid(self, c: char) -> bool:
        if ord(c) <= ord('9') and ord(c) >= ord('0'):
            return True
        #if ord(c) <= ord('Z') and ord(c) >= ord('A'):
        #    return True
        if ord(c) <= ord('z') and ord(c) >= ord('a'):
            return True
        #print(f"skipping {c}")
        return False