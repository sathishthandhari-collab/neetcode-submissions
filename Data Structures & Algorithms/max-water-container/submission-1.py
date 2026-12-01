class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights)-1
        max_area = 0
        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            max_area = max(max_area, height * width)

            if heights[left] <= heights[right]:
                cur_height = heights[left]
                while left < right and heights[left] <= cur_height:
                    left+=1
            else:
                cur_height = heights[right]
                while left < right and heights[right] <= cur_height:
                    right -=1
        return max_area