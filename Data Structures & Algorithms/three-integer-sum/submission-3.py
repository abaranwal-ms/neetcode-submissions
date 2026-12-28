class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()

        res = []

        for i in range(0, len(nums)-2):

            if i and nums[i] == nums[i-1]:
                continue

            #2 sum search

            st = i + 1
            en = len(nums) - 1

            targetSum =  -nums[i]

            while st < en:

                cSum = nums[st] + nums[en]

                if cSum > targetSum:
                    en -= 1
                elif cSum < targetSum:
                    st += 1
                else: #cSum == targetSum
                    # add to result
                    res.append([nums[i], nums[st], nums[en]])
                    
                    st += 1
                    en -= 1
                    #skip all duplicate st from start

                    while nums[st] == nums[st -1] and st < en:
                            st += 1
                
        return res    