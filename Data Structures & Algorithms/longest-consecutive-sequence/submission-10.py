class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        lcs = defaultdict(int)

        maxLcs = 0

        for num in nums:
            if lcs[num] != 0:
                continue

            '''
            5 3 4 1 2

            5 = 1
            5-0 = 1
            5+0 = 1

            3 = 1
            3-0 = 1
            3 + 0 = 1

            4 = 1 + 1 + 1
            4 - 1 = 3 # 3 = 3
            4 + 1 = 3 # 5 = 3

            1 = 1

            2 = 1 + lcs[1] + lcs[3] # 1 + 1 + 3 # 5
            2 - 1 = 5 # 1 = 5
            2 + 3 = 5 # 5 = 5

            '''
            lcs[num] = 1 + lcs[num - 1] + lcs[num + 1]
            #print(f"0 {num} : {lcs[num]}" )
            #boundary
            #print(f"1 {num - lcs[num - 1]} : {lcs[num]}")
            lcs[num - lcs[num - 1]] = lcs[num]
            
            #print(f"2 {num + lcs[num + 1]} : {lcs[num]}")
            lcs[num + lcs[num + 1]] = lcs[num]

            maxLcs = max(maxLcs, lcs[num])

        
        return maxLcs



        '''
        if a node contains lcs

            lcs[n] = lcs[n-1] + lcs[n+1]

            lcs[n-1] = 

        '''

         
        return longestLcs

            
                

