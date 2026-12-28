class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        '''
        1 2 3 0 4 5 6 7

        1 -> 2 

        lcs[1] = 1
        left[1] = -1
        right[1] = -1

        2 => lcs[1]
        right[1] = 2
        left[2] = 1

        3 => lcs[2] + 1
        left[3] = left[2] = 1
        right[1] = 3

        0 => lcs[]
        #no left elemenet yet
        0 .. 1
        right[1] is 3
        left[3] = 0 #lcs got longer

        4 => find left of 3 0 lcs gets longer
        right of 0 is 4 (for -1 update)

        '''

        left = {}
        right = {}
        visited = {}

        longestLcs = 0

        for num in nums:
            if num in visited: continue
            
            visited[num] = True
            right[num] = left[num] = num # a number is its own boundary

            lower = num - 1
            upper = num + 1

            lowestKnown = num

            if lower in visited:
                right[left[lower]] = num
                lowestKnown = left[num] = left[lower]
            
            if upper in visited:
                left[right[upper]] = left[num]
                right[lowestKnown] = right[num] = right[upper]

         
            
            longestLcs = max(longestLcs, right[num] - left[num] + 1)
         
        return longestLcs

            
                

