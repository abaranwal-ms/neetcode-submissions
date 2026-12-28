class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftProd =  [1] * len(nums)
        rightProd = [1] * len(nums)

        prod = 1
        
        for i in range(0, len(nums)):
            leftProd[i] = prod
            if (i!=len(nums)-1):
                prod *= nums[i]
        
        prod = 1

        for i in range(len(nums)-1, -1, -1):
            rightProd[i] = prod
            
            if (i!=0):
                prod *= nums[i]


        
        op = []

        for ind in range(0, len(nums)):
            op .append(leftProd[ind] * rightProd[ind])
        
        return op