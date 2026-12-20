class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        d = {}

        for str in strs:
            #str = strs[ind]
            sortedRep = self.sortedV(str)

            if sortedRep in d:
                d[sortedRep].append(str)
            else:
                d[sortedRep] = [str]
        
        return list(d.values())


    def sortedV(self, word: str) -> str:
        l = list(word)
        l.sort()
        return ''.join(l)
        '''
        myList = []
        for c in word:
            myList.append(c)
        myList.sort()

        return ''.join(myList)
        '''