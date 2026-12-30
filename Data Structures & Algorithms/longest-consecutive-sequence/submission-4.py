class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        nums_set = set(nums)
        possible_starts = [] 

        longest = 0

        for i in range(len(nums)):
            if (nums[i] - 1) not in nums_set:
                possible_starts.append(i)
            
        for i in range(len(possible_starts)):
            length = 1
            current_index = possible_starts[i]
            while (nums[current_index] + length) in nums_set:
                length += 1
            longest = max(length, longest)
        
        return longest
