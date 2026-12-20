class Solution:

    def encode(self, strs: List[str]) -> str:
        #wor, wor1, work2
        #3wor4wor15work2
        #length = 200 can be represented by 3 characters
        # so # subject = 003wor004wor1005work2
        #  total word = 100
        # represented by 3 chars
        # so encoded = 003003wor004wor1005work2
        # wordCount then word length then word concatenated

        wordCount = str(len(strs)).zfill(3)

        indivWords = []

        for word in strs:
            wordLen = str(len(word)).zfill(3)

            indivWords.append(wordLen+word)

        return wordCount + ''.join(indivWords)

        

    def decode(self, s: str) -> List[str]:

        print(s)

        #first reach count of word
        wordCount = int(s[:3])

        strs = [] 

        stInd = 3

        for i in range(0, wordCount):
            
            wordLen = int(s[stInd:stInd+3])
            
            stInd += 3
            
            word = s[stInd:stInd+wordLen]

            strs.append(word)

            stInd = stInd+wordLen
        return strs

