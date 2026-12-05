class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # two pointer approach

        # start from left and right ends checking storage with moving the smaller one inward until they overlap

        left = 0
        right = len(heights) - 1
        max_area = 0
        while left < right:
            area = min(heights[left], heights[right])*(right-left)
            max_area = max(max_area, area)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return max_area