class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        total = 0
        maxVol = 0
        while left < right:
            maxVol = abs(right - left) * min(heights[left], heights[right])
            total = max(total, maxVol)

            if heights[left] < heights[left + 1] or heights[right] >= heights[left]:
                left += 1
            else:
                right -= 1
        return total


