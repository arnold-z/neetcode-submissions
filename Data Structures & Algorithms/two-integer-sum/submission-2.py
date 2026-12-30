class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        indices = []
        # populate map with all number-index pairs
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in map:
                return [map[complement], i]
            map[nums[i]] = i
            
            
            