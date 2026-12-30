class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefix = [1] * len(nums)
        postfix = [1] * len(nums)

        running_product = 1
        for i in range(len(nums)):
            prefix[i] = running_product
            running_product *= nums[i]
        
        running_product = 1
        for i in range(len(nums)):
            postfix[len(nums) - i - 1] = running_product
            running_product *= nums[len(nums) - i - 1] 
            
        output = [0] * len(nums)
        for i in range(len(nums)):
            output[i] = prefix[i] * postfix[i]
        return output

    
