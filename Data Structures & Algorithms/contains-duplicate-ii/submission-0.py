class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        '''
            1 2 1 3 1

            1 1 

            0 k
            l r  r + 1

        '''

        if len(nums) <= 1: return False

        debug = False

        freq = {}
        
        l = 0
        freq[nums[0]] = 1

        for r in range(1, len(nums)):
            
            while r - l > k:
                #shrink
                freq[nums[l]] -= 1
                l += 1

            currFreq = freq[nums[r]] = freq.get(nums[r], 0) + 1

            if debug: print(f"w: {nums[l:r+1]}")
            if debug: print(f"d: {freq}")

            if currFreq > 1:
                return True

        return False
        

