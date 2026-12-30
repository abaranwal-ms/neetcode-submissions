class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        
        '''
        there are len(arr) - k subarrays.

        0 1 2
        2

        lat subArray starts at 3 - 2 

        '''

        currSum = 0
        count = 0

        debug  = False

        threshold *= k

        for l in range(0, len(arr) - k + 1):
            r = l + k - 1

            if l == 0:
                #we need to calculate sum
                sum = 0
                for i in range(l, r + 1):
                    sum += arr[i]
                currSum = sum
            
            else :
                currSum -= arr[l - 1]
                currSum += arr[r]

            # avg = sum / count (k)
            # avg > thr
            # => sum > thr * k

            if debug: print(f"checking {arr[l:r+1]} {currSum}")

            if currSum >= threshold:
                count += 1
                if debug: print(f"counting {arr[l:r+1]}")

        return count