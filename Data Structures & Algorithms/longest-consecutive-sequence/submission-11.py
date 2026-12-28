class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        s = set(nums)

        maxLcs = 0

        for num in nums:
            if (num-1) in s:
                continue
            
            l = 1
            while (num + l) in s: l += 1
            
            maxLcs = max(l, maxLcs)

        return maxLcs

            
                

