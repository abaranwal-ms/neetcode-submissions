class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        occuredPrev = set()
        for num in nums:
            if num in occuredPrev:
                return True
            occuredPrev.add(num)
        return False
        