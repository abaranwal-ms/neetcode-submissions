class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        '''
        ## 2 1 5

        # i ... j 

        #

        if j + 1 adding > target, try to curtail from back

        2 1 5 1 5 3 4 6

        2 2 5 1 5 3 4 6

        2 2 5
        2 2 5 1 #nothing can be curtailed

        2 2 5 1 5
        first 2 digits curtailed

        5 1 5

        next we add 3, but it has reached 10 with previous, so a max of 3 is to be used.

        so, next subarray is 1 5 3 and we try to build from there.

        '''

        minSoFar = len(nums) + 1
        subArrayFound = False
        l = 0
        curSum = nums[0]
        debug = False
        if curSum >= target:
            return 1

        for r in range(1, len(nums)):
            curSum += nums[r]
            
            while r - l + 1 > minSoFar:
                #reduce minSoFar elements
                curSum -= nums[l]
                l += 1

            if curSum >= target:
                #try curtailing
                while l<=r and curSum - nums[l] >= target:
                    curSum -= nums[l]
                    l += 1
                    
                if debug: print(f"window is now: {nums[l: r + 1]}")
                
                subArrayFound = True
                minSoFar = r - l + 1
        
        if not subArrayFound:
            return 0

        return minSoFar