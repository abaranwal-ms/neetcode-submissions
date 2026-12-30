class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        l = 0
        maxW = 1
        prevSign = 0 #options are '<', '>' '='

        debug = False

        for r in range(1, len(arr)):
            #window len decides the kind of next elem accepted. if even 0 2 1 2 and < then next is < (1 < 2)
            # else next is > (flip) 0 2 1 2 1 (2>1)

            #but a repeat is never accepted, if arr[r] == arr[r-1]
            # move l = r, prevSign = '='

            newSign = self.getSign(arr[r-1], arr[r])

            if newSign == 0:
                 l = r
                 prevSign = newSign
                 #maxW = max(maxW, 1) already >= 1
            elif prevSign == 0 or newSign == prevSign:
                #its l = r - 1, just store prevSign
                prevSign = newSign
                maxW = max(maxW, 2)
                l = r - 1
                if debug: print(f"e2: accepting {arr[l: r + 1]}")
            else:
                maxW = max(maxW, r + 1 - l)
                if debug: print(f": accepting {arr[l: r + 1]}")
                prevSign = newSign
        
        return maxW

    def getSign(self, c1: char, c2: char) -> int:

        if c1 < c2:
            return -1 #lt
        elif c1 > c2:
            return 1 #gt
        else:
            return 0
        
    '''
    # 2 3 2 1

    2 3 2 is valid
     comes 1
     2 < 3 cur sign
     but 2 > 1 new sign
     calls flip prevSign = > and l is now 3 2 1

     2 <3 >  2 .. > 1
     
    < > < > < > < > >

    > < > < <

     < > < <



    '''