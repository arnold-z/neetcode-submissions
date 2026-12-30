class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        for i in range(len(nums)):
            # set product_sum to multiplicative identity (1)
            product_sum = 1 
            for j in range(len(nums)):
                if i == j:
                    continue
                product_sum *= nums[j]
            output.append(product_sum)
        return output       