class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left = 0
        right = len(heights) - 1
        max_amt = 0

        while left < right:
            min_height = min(heights[left], heights[right])
            width = right - left
            current_amt = min_height * width
            max_amt = max(max_amt, current_amt)
            # move left or right pointer based on who is the shortest, since height is bottlenecking factor for water amount
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return max_amt

