class Solution:
    def maxArea(self, heights: List[int]) -> int:
        if len(heights) == 0:
            return 0
        best = 0
        left = 0
        right = len(heights) - 1
        while left < right:
            width = (right - left) * min(heights[left], heights[right])
            best = max(best, width)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return best


