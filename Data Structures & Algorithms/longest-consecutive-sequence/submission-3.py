class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if len(nums) == 0:
            return 0
        
        max_longest = 0
        for i in range(len(nums)):
            longest = 1
            current_start = nums[i]
            j = 0
            while j < len(nums):
                if nums[j] == (current_start+1):
                    current_start = nums[j]
                    longest += 1
                    j = 0
                else:
                    j += 1
            if longest > max_longest:
                max_longest = longest
        return max_longest

