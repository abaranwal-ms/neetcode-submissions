class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        occuredPrev = {}
        for num in nums:
            if num in occuredPrev:
                return True
            occuredPrev[num] = 1
        return False
        