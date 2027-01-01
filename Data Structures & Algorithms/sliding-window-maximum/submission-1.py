class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        heap = []
        output = []

        for l in range(len(nums) - k + 1):
            r = l + k - 1

            if l == 0:
                for ind in range(0, r):
                    heapq.heappush(heap, [-nums[ind], ind])
            else:
                # l - 1 is to be removed
                # r is to be added
                while len(heap) > 0 and heap[0][1] <= l - 1: # any top element which has index less than l should be pruned
                    heapq.heappop(heap)

            heapq.heappush(heap, [-nums[r], r])

            output.append(-heap[0][0])
        
        return output
                    