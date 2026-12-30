class Solution:
    def trap(self, height: List[int]) -> int:
        
        n = len(height)

        left_prefix = [0] * n
        right_prefix = [0] * n

        left_prefix[0] = height[0]
        for i in range(1, n):
            left_prefix[i] = max(left_prefix[i - 1], height[i])
        
        right_prefix[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            right_prefix[i] = max(right_prefix[i + 1], height[i])
        
        res = 0
        for i in range(n):
            res += min(left_prefix[i], right_prefix[i]) - height[i]
        return res