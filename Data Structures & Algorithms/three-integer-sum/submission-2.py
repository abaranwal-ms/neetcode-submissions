class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()

        res = []

        freq = defaultdict(int)

        for num in nums:
            freq[num] += 1


        for i in range(0, len(nums)-2):

            freq[nums[i]] -= 1 #imp: frequency to be reduced as this i will not ne reused

            if i and nums[i] == nums[i-1]:
                continue

            for j in range(i+1, len(nums)-1):

                freq[nums[j]] -= 1 #reduce first, so that no further usage of this index as 2nd index in result

                if (j > i + 1) and nums[j] == nums[j-1]:
                    continue

                requiredSum = 0 - (nums[i] + nums[j])

                if freq[requiredSum] > 0:
                   res.append([nums[i], nums[j], requiredSum])

            for j in range(i+1, len(nums)-1):
                freq[nums[j]] += 1 #imp restore, as next i will need these. 

        return res    