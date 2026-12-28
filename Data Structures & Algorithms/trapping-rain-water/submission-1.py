class Solution:
    def trap(self, height: List[int]) -> int:
        if not height: return 0
        totArea = 0
        s = []

        for i in range(len(height)):
            currElem = height[i]
            while s and currElem > height[s[-1]]:
                mid = height[s.pop()]
                if s:
                    #left wall is s[-1]
                    #right = currElem
                    #width is rightWall ind - leftWallInd - 1
                    left = height[s[-1]]
                    ht = min(left, currElem) - mid
                    width = i - s[-1] - 1
                    totArea += width * ht
            s.append(i)
        return totArea
        '''

        3 5 7 8  20

        3 5

        0 1

        3 5

        right = 
        left = 

        3 5 7



        7 4 3 2 11 12

        5 7 8 6 9



        # a stack needed here is a simple list, where list[-1] is the top element and .pop() will give the last element out


        '''

