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
        numSet = set()

        numSet.add(nums[0])

        for r in range(1, len(nums)):
            
            while r - l > k and l < r:
                #shrink
                if nums[l] in numSet:
                    numSet.remove(nums[l])
                else:
                    print(f"logic broken {numSet} id:{l} val: {nums[l]}")
                l += 1

            if debug: print(f"w: {nums[l:r+1]}")
            if debug: print(f"d: {numSet}")

            if nums[r] in numSet:
                return True
            numSet.add(nums[r])

        return False
        

