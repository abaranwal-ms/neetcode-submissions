class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i = 1
        j = len(nums)
        d1 = {}
        d1[nums[0]] = 0
        while i<j:
            bal = target - nums[i]
            if bal in d1:
                return [d1[bal], i]
            d1[nums[i]] = i
            i += 1
        return [-1, -1]