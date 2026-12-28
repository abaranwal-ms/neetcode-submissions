class Solution:
    def trap(self, height: List[int]) -> int:

        # 0 3 5 7
        

        # 3 2 7 
        
        # 9 3 5 7

        # 12 3 0  11 5 7

        totArea = 0

        l, r, leftMax, rightMax = 0, len(height) - 1, height[0], height[len(height) - 1]

        while l < r:

            if leftMax < rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                cArea = (leftMax - height[l])

            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                cArea = (rightMax - height[r])

            totArea += cArea

        return totArea

